#!/usr/bin/env python3
"""pcdogs.py FILE [--list] [--svg OUT] [--png OUT] - reads a drawing of PC-DOGS 3.1B to the last word and complains about anything it doesn't know.

    python3 -I pcdogs.py DRAWING --list          every object, view by view
    python3 -I pcdogs.py DRAWING --png a.png     a plain picture (needs Pillow), --all shows view C and properties text too
"""
import math,struct,sys
MM=100000; NONE=-1000000000; UNITS={0:'cm',1:'m',2:'mm',3:'inch',4:'ft'}
class Bad(Exception): pass
def words(path):
    b=open(path,'rb').read()
    if b[:1]==b';': return expand(b)
    if len(b)%2000 or not b: raise Bad('length is not a whole number of 2000-byte blocks')
    return struct.unpack('<%di'%(len(b)//4),b)
def expand(b):
    """a compressed drawing (.CPS), which is text: numbers in base 95 with the space as 0. The first character of each number says how to read it.
    No number runs over the end of a line; a line that stops short of 80 characters ends in ~, which no number begins with"""
    out=[]; lines=b.decode('ascii').rstrip('\x1a').split('\r\n')
    if lines.pop(): raise Bad('the compressed file does not end with a line end')
    for k,t in enumerate(lines):
        i=0
        def num(n,first):
            if len(t)<i+n: raise Bad(f'line {k+1} of the compressed file ends inside a number')
            for c in t[i+1:i+n]: first=first*95+ord(c)-32
            return first
        while i<len(t):
            c=ord(t[i])-32
            if c<=26: out.append(num(5,c)); i+=5              # space to :   five digits, positive
            elif c<=40: out.append(num(3,c-27)); i+=3         # ; to H       three digits, positive
            elif c<=67: out.append(-num(5,c-41)); i+=5        # I to c       five digits, negative
            elif c<=81: out.append(-num(3,c-68)); i+=3        # d to q       three digits, negative
            elif 82<=c<=89: out+=[0]*num(2,c-82); i+=2        # r to y       a run of zeros, two digits
            elif 90<=c<=93: out+=[0]*(c-89); i+=1             # z { | }      1 to 4 zeros
            elif t[i:]=='~': break
            else: raise Bad(f'{t[i]!r} in line {k+1} of the compressed file')
        if i==len(t) and i!=80: raise Bad(f'line {k+1} of the compressed file is {i} long without a ~')
    if out[0]*500!=len(out)-1: raise Bad(f'{len(out)-1} words where {out[0]} blocks were promised')
    return tuple(out[1:])
def chars(ws):      # DOS code page 437, except two codes that the program uses for its own signs: B0 is the degree sign and F9 the diameter sign
    return ''.join({0xb0:'°',0xf9:'Ø'}.get(c) or bytes([c]).decode('cp437') for c in b''.join(struct.pack('<i',w) for w in ws).rstrip(b' '))
class Item:
    def __init__(s,**k): s.__dict__.update(k)
    def __repr__(s): return ('- ' if s.dead else '  ')+f'{s.kind:7}'+' '.join(f'{k}={v}' for k,v in s.__dict__.items() if k not in('kind','dead','words','at'))
def p(x,y): return (x/MM,y/MM)
def item(w,say,at):
    """one record: w starts at its first word. Returns the item and its length in words"""
    t=abs(w[0]); kind=t>>12; more=t>>7&31; under=t>>6&1; sub=t>>3&7; pen=t&7; n=6*(more+1); r=w[:n]; dead=w[0]<0; o=dict(dead=dead,at=at,pen=pen)
    if len(r)<n: raise Bad(f'{at}: record runs out of its block')
    def zero(*idx):
        for i in idx:
            if r[i]: say(f'{at}: word {i+1} of kind {kind} is {r[i]}, expected 0')
    if kind in(1,2) and (more or under): say(f'{at}: unexpected bits in {t:#x}')
    if kind==1:
        zero(1); a,b=p(*r[2:4]),p(*r[4:6])
        if (r[4]-r[2],r[5]-r[3])==(1,1): return Item(kind='point',xy=a,style=sub,**o),n
        return Item(kind='line',a=a,b=b,style=sub,**o),n
    if kind==2:
        s=p(*r[4:6]); return Item(kind='arc',start=s,centre=(s[0]+r[2]/MM,s[1]+r[3]/MM),sweep=r[1]/1e6,style=sub,**o),n
    if kind==3:
        f=-r[1]-0x1000000; end=n-6+sub
        if f<0: say(f'{at}: odd text flags {r[1]}')
        zero(7); zero(*range(end,n))
        if r[4]!=4: say(f'{at}: word 5 of a text is {r[4]}')
        return Item(kind='text',xy=p(*r[2:4]),height=r[5]/MM,angle=(f&0x3fffff)/1e4,italic=f>>22&1,props=f>>23&1,just='LCR'[r[6]] if r[6] in(0,1,2) else r[6],underline=under,text=chars(r[8:end]),**o),n
    if kind==4:
        f=-r[1]-0x1000000; end=n-6+sub; zero(5); zero(*range(end,n))
        if r[2]!=4: say(f'{at}: word 3 of a dimension is {r[2]}')
        fam={0:'linear',1:'radial',2:'angular'}.get(f>>22,f>>22)
        return Item(kind='dim',family=fam,angle=(f&0x3fffff)/1e4,height=r[3]/MM,flags=r[4],pts=[r[i:i+2] for i in range(6,20,2)],text=chars(r[20:end]),under=under,**o),n
    if kind==5:
        last=r[3]
        if pen==0: return Item(kind='hatch',count=r[1],lines=r[2],last=last,xy=p(*r[4:6]),sub=sub,**o),n
        keys=[p(*r[i:i+2]) for i in(10,8,6) if r[i]!=NONE]; zero(2,12,13,14)
        return Item(kind='symbol',name=chars(r[15:18]),type=('flexible','defined','fixed','skew')[sub] if sub<4 else sub,linked=pen==3,count=r[1],last=last,keys=keys,mark=p(*r[4:6]),**o),n
    raise Bad(f'{at}: unknown kind {kind} ({w[0]})')
class Drawing:
    def __init__(s,w,say=None):
        s.notes=[]; say=say or s.notes.append; s.w=w; B=lambda k,i: w[(k-1)*500+i-1]     # block and word, both from 1
        if B(1,1)!=310: raise Bad(f'first word is {B(1,1)}, not 310')
        s.level=B(1,1); s.closed=B(1,4)==1; s.units=UNITS.get(B(1,6),B(1,6)); s.paper=(B(1,7)/MM,B(1,8)/MM); s.nblocks=len(w)//500
        s.dashes={7:[x/MM for x in w[42:50]],8:[x/MM for x in w[51:59]]}; s.views={}; used=set()
        for v in range(41):       # view 40 is C. Block 2 is where view 0 begins
            first=B(1,60+v) if v else 2; r=w[1000+(v-1)*50:1050+(v-1)*50] if v else None
            if not first: continue
            num,den=r[6:8] if v else (1,1); nx,ny=(r[8],r[10]) if v else (1,1); out=[]
            if v and (r[9]*nx!=r[4] or r[11]*ny!=r[5]): say(f'view {v}: the tiles do not cover the paper')
            for tile in range(nx*ny):          # the tiles of a view start in blocks that follow one another; row by row from the bottom left
                k=first+tile; last=None
                while k:
                    if k in used or k+5>s.nblocks: raise Bad(f'block chain of view {v} is broken at {k}')
                    used.add(k); base=(k+4)*500; b=w[base:base+500]
                    if b[0]!=k: say(f'block {k} calls itself {b[0]}')
                    if any(b[3:6]): say(f'block {k} has more in its header: {b[3:6]}')
                    i=6; end=b[1]-1
                    while i<end: it,n=item(b[i:end],say,f'{k}{i//6:02}'); it.n=k*100+i//6; it.tile=tile+1; it.end=it.n+n//6-1; out.append(it); i+=n
                    if any(b[end:]): say(f'block {k} has {sum(map(bool,b[end:]))} words left over after its end')
                    last=k; k=b[2]
                want=w[18] if v==0 else r[14+tile]
                if want!=last: say(f'view {v}, tile {tile+1}: last block is {last}, the table says {want}')
            s.views[v]=Item(kind='view',dead=False,num=num,den=den,tiles=nx*ny,origin=p(*r[47:49]) if v else (0,0),items=out)
        if B(1,13)!=max(used)+1: say(f'next free block is {B(1,13)}, highest used {max(used)}')
        for k in range(2,s.nblocks-4):
            if k not in used: say(f'block {k} belongs to no view')
        for v in s.views.values():
            for i,it in enumerate(v.items):
                if it.kind in('hatch','symbol'):
                    j=next((j for j,x in enumerate(v.items) if x.end==it.last),-1)
                    if j-i!=it.count: say(f'group at {it.at} should have {it.count} objects, found {j-i}')
                    if it.dead:
                        for x in v.items[i+1:i+1+it.count]: x.dead=True       # the file doesn't mark them, but the program drops them when it compacts
STYLE={1:(2.5,1.5),2:(9,1.5,2,1.5),3:(6.5,1.5)}      # they repeat every 4, 14 and 8 mm, by the plotter
def strokes(d,show_all=False):
    """[(pen, [points], style)] and [(text...)] of everything that is shown"""
    L=[];T=[]
    def ln(it,*q,style=0): L.append((it.pen,list(q),style))
    def arc(it,c,s,sw,style=0):
        r=math.hypot(s[0]-c[0],s[1]-c[1]); a=math.atan2(s[1]-c[1],s[0]-c[0]); n=max(2,int(abs(sw)/4)+1); ln(it,*[(c[0]+r*math.cos(a+math.radians(sw*i/n)),c[1]+r*math.sin(a+math.radians(sw*i/n))) for i in range(n+1)],style=style)
    def head(it,a,b):
        if a==b: return
        t=math.atan2(a[1]-b[1],a[0]-b[0])
        for e in(.124,-.124): ln(it,b,(b[0]+4.03*math.cos(t+e),b[1]+4.03*math.sin(t+e)))        # 4 mm long and 1 mm wide, by the plotter
    for v,vw in d.views.items():
        if v==40 and not show_all: continue
        for it in vw.items:
            if it.dead: continue
            if it.kind=='line': ln(it,it.a,it.b,style=it.style)
            elif it.kind=='point' and show_all: ln(it,it.xy,(it.xy[0]+.3,it.xy[1]))
            elif it.kind=='arc': arc(it,it.centre,it.start,it.sweep,it.style)
            elif it.kind=='text' and (show_all or not it.props): T.append((it.pen,it.xy,it.height,it.angle,it.text,it.italic,it.underline))
            elif it.kind=='dim':
                q=[p(*x) for x in it.pts]; z=lambda i: it.pts[i]!=(0,0)
                if it.family=='angular':
                    s1,s2=it.pts[0][0]/1e6,it.pts[0][1]/1e6; a=q[1]; c=(a[0]+q[2][0],a[1]+q[2][1])
                    for tip,sw in((a,s1),(q[3],s2)):
                        if tip==(0,0): continue
                        arc(it,c,tip,sw); r=math.hypot(tip[0]-c[0],tip[1]-c[1]) or 1; k=math.copysign(4/r,sw); u,v=tip[0]-c[0],tip[1]-c[1]
                        head(it,(c[0]+u*math.cos(k)-v*math.sin(k),c[1]+u*math.sin(k)+v*math.cos(k)),tip)
                elif it.family=='radial': ln(it,q[0],q[1]); head(it,q[0],q[1]); ln(it,q[0],q[2]); head(it,q[0],q[2]); ln(it,q[3],q[5],q[6])
                else:
                    ln(it,q[0],q[1]); head(it,q[0],q[1])
                    if z(2) or z(3): ln(it,q[2],q[3]); head(it,q[2],q[3])
                    if z(6) and z(2):
                        for tip,far in((q[1],q[5]),(q[3],q[6])):
                            e=math.hypot(tip[0]-far[0],tip[1]-far[1]) or 1; ln(it,far,(tip[0]+(tip[0]-far[0])*3/e,tip[1]+(tip[1]-far[1])*3/e))
                if it.pts[4][0]!=NONE and it.text: T.append((it.pen,q[4],it.height,it.angle,it.text,0,0))
    return L,T
PEN=['#7f7f7f','#000000','#0000d0','#00a000','#00a0a0','#d00000','#a000a0','#a06000']
def png(d,out,show_all=False,width=1200):
    from PIL import Image,ImageDraw,ImageFont
    s=width/d.paper[0]; H=int(d.paper[1]*s); im=Image.new('RGB',(width+1,H+1),'white'); g=ImageDraw.Draw(im); P=lambda q:(q[0]*s,H-q[1]*s); L,T=strokes(d,show_all); g.rectangle((0,0,width,H),outline='#c0c0c0')
    dash=dict(STYLE); dash.update({5:d.dashes[7],6:d.dashes[8]})
    for pen,q,style in L:
        pat=dash.get(style)
        for a,b in zip(q,q[1:]):
            if not pat or not any(pat): g.line((*P(a),*P(b)),fill=PEN[pen]); continue
            n=math.hypot(b[0]-a[0],b[1]-a[1]); x=0;i=0
            while x<n and n:
                e=min(n,x+pat[i%len(pat)])
                if i%2==0: g.line((*P((a[0]+(b[0]-a[0])*x/n,a[1]+(b[1]-a[1])*x/n)),*P((a[0]+(b[0]-a[0])*e/n,a[1]+(b[1]-a[1])*e/n))),fill=PEN[pen])
                x=e+1e-9; i+=1
    for pen,(x,y),h,ang,t,it,un in T:
        w=h*6/7*len(t); f=ImageFont.load_default(40); W=int(f.getlength(t))+2; m=Image.new('L',(W,48)); ImageDraw.Draw(m).text((0,0),t,font=f,fill=255); m=m.resize((max(1,int(w*s)),max(1,int(h*s*1.35)))); m=m.rotate(ang,expand=True)
        # bottom left of the text, turned about it
        q=[(0,0),(w,0),(w,h*1.35),(0,h*1.35)]; c,k=math.cos(math.radians(ang)),math.sin(math.radians(ang)); q=[(x+a*c-(b-.2*h)*k,y+a*k+(b-.2*h)*c) for a,b in q]; X=min(P(v)[0] for v in q); Y=min(P(v)[1] for v in q)
        im.paste(Image.new('RGB',m.size,PEN[pen]),(int(X),int(Y)),m)
        if un: g.line((*P((x,y-h*.3)),*P((x+w*c,y+w*k-h*.3))),fill=PEN[pen])
    im.save(out)
def main(a):
    f=[x for x in a if x[:2]!='--']; d=Drawing(words(f[0])); al='--all' in a
    print(f"{f[0].split('/')[-1]}: level {d.level/100:.2f}, paper {d.paper[0]:g} x {d.paper[1]:g} mm, units {d.units}, {'closed' if d.closed else 'left open'}; "+', '.join(f"view {'C' if v==40 else v} (scale {x.num}/{x.den}{', origin %g,%g'%x.origin if any(x.origin) else ''}): {sum(not i.dead for i in x.items)} objects, {sum(i.dead for i in x.items)} erased" for v,x in d.views.items()))
    for n in d.notes: print('  ??',n)
    if '--list' in a:
        for v,x in d.views.items():
            print('view','C' if v==40 else v)
            for i in x.items: print('  ',i)
    if '--png' in a: png(d,a[a.index('--png')+1],al)
    return 1 if d.notes else 0
if __name__=='__main__':
    try: sys.exit(main([x for i,x in enumerate(sys.argv[1:]) if not(i and sys.argv[i]=='--png') or x=='--png'] if False else sys.argv[1:]))
    except Bad as e: print('BAD',e); sys.exit(2)
