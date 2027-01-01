#!/usr/bin/env python3
"""verify.py FOLDER  reads the fine drawings with mcdump's record walker and compares them with the numbers that were typed"""
import sys,struct,math,os,re
here=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(here,'mcdump.py'),encoding='utf-8').read()
src=src.rstrip()
if src.endswith('main()') and not src.endswith('def main()'): src=src[:-6]
M={'__name__':'mcdump'}; exec(compile(src,'mcdump.py','exec'),M)
D=sys.argv[1]
def rec(n,ext='PRT'):
    b=open(f'{D}/{n}.{ext}','rb').read(); v,s,lay,grp,o=M['head'](b); out=[]; end=o
    for p,t,sz in M['records'](b,o,v):
        d=p+6; k=t&31; end=p+sz
        at=dict(style=b[p+2]&15,pen=(b[p+2]>>4)+1,width=b[p+3]>>4,colour=b[p+3]&15,layer=b[p+4],group=b[p+5])
        f={2:2,3:4,4:3,5:5,19:5,20:7}.get(k)
        out.append((k,list(struct.unpack_from('<%df'%f,b,d)) if f else [],at,b[p:p+sz],t))
    assert end==len(b),(n,'records end at',end,len(b))
    return out,lay,grp,b
def L(a,b,c,d): return (3,[a,b,c,d])
def C(x,y,r): return (4,[x,y,r])
def A(x,y,r,a,b): return (5,[x,y,r,math.radians(a),math.radians(b)])
base=L(20,20,80,50); B=L(20,70,80,70)
def rect(a,b,c,d): return [L(a,b,c,b),L(c,b,c,d),L(c,d,a,d),L(a,d,a,b)]
E={'line-base':[base],'line-colour12':[base],'line-style3':[base],'line-width4':[base],'line-pen5':[base],'line-layer3':[base],'line-group3':[base],'line-layer3-named':[base],
 'two-lines':[base,B],'two-lines-deleted':[base],'two-lines-moved':[base,L(20,90,80,90)],'two-lines-turned':[base,L(20,70,20+60*math.cos(math.pi/6),100)],'two-lines-mirrored':[L(180,20,120,50),B],
 'line-negative':[L(-80,-50,-20,-10)],'line-large':[L(0,0,1e6,5e5)],'line-fraction':[L(12.345,6.789,87.654,43.21)],'line-tiny':[L(10,10,10.004,10.002),L(20,20,80,20)],
 'point':[(2,[40,30])],'rectangle':rect(20,20,80,60),
 'circle':[C(60,50,20)],'circle-radius':[C(60,50,12.5)],'circle-3points':[C(60,40,20)],'circle-concentric':[C(60,50,20),C(60,50,25)],
 'circle-tangent-2lines':[L(20,20,120,20),L(20,20,20,100),C(30,30,10)],'circle-tangent-3lines':[L(20,20,100,20),L(100,20,20,80),L(20,80,20,20),C(40,40,20)],
 'arc':[A(60,50,20,0,90)],'arc-other-side':[A(60,50,20,90,360)],'arc-across-0':[A(60,50,20,-60,60)],'arc-3points':[A(40,20,20,0,180)],
 'arc-ends-90deg':[A(40,50,20*2**.5,225,315)],'arc-ends-180deg':[A(40,30,20,180,360)],
 'arc-concentric':[A(40,20,20,0,180),A(40,20,26,0,180)],'arc-tangent':[L(20,20,80,20),A(80,30,10,-90,90)],
 'ellipse':[(19,[60,50,30,15,0])],'ellipse-turned':[(19,[60,50,30,15,math.radians(30)])],

 'ellipse-part':[(20,[60,50,30,15,0,math.atan2(20/15,25/30),math.atan2(-10/15,-30/30)])],
 'line-recoloured':[base],'units-inch':[L(0,0,101.6,50.8)],'units-foot':[L(0,0,304.8,152.4)],'units-metre':[L(0,0,100,50)],'grid-origin':[L(27,33,87,63)],
 'polygon-5':[],'lines-double':[L(20,20,100,20),L(20,28,100-8*math.tan(math.atan(2)/2),28),L(100,20,120,60),L(100-8*math.tan(math.atan(2)/2),28,120-8*2/5**.5,60+8/5**.5)],
 'line-parallel':[L(20,20,100,40),L(20-10/17**.5,20+40/17**.5,100-10/17**.5,40+40/17**.5)],
 'many-objects':[L(20+i,20 if i%2==0 else 40,21+i,40 if i%2==0 else 20) for i in range(200)]+[C(30+20*i,55+12*j,3) for j in range(8) for i in range(10)],
}
pv=[(60+25*math.cos(math.radians(90+72*i)),50+25*math.sin(math.radians(90+72*i))) for i in range(5)]
E['polygon-5']=[L(*pv[i],*pv[(i+1)%5]) for i in range(5)]
def same(x,y,angle=False):
    if angle: return abs((x-y+math.pi)%(2*math.pi)-math.pi)<2e-4
    return abs(x-y)<=max(2e-3,abs(y)*1e-6)
def match(got,want):
    k,f,*_=got
    if k!=want[0]: return False
    w=want[1]
    if k==3: return all(map(same,f,w)) or all(map(same,f,w[2:]+w[:2]))
    if k==20: return all(same(x,y) for x,y in zip(f[:4],w[:4])) and all(same(x,y,True) for x,y in zip(f[4:],w[4:]))
    if k==5: return all(map(same,f[:3],w[:3])) and same(f[3],w[3],True) and same(f[4],w[4],True)
    return all(same(x,y) for x,y in zip(f,w))
ATTR={'line-style3':dict(style=3),'line-width4':dict(width=4),'line-pen5':dict(pen=5),'line-layer3':dict(layer=3),'line-layer3-named':dict(layer=3),'line-group3':dict(group=3),'line-colour12':dict(colour=12)}
bad=0; done=0
for n,want in E.items():
    if not os.path.exists(f'{D}/{n}.PRT'): print('missing',n); continue
    got,lay,grp,b=rec(n); done+=1; left=list(got); miss=[]
    for w in want:
        for g in left:
            if match(g,w): left.remove(g); break
        else: miss.append(w)
    if miss or left: bad+=1; print('DIFF',n,'wanted',[(k,[round(x,3) for x in f]) for k,f in miss],'file has',[(g[0],[round(x,4) for x in g[1]]) for g in left])
    if n.startswith('line-') and len(want)==1 and got:
        exp=dict(style=1,pen=1,width=1,colour=6,layer=0,group=0); exp.update(ATTR.get(n,{}))
        if n in('line-base',)+tuple(ATTR) and got[0][2]!=exp: bad+=1; print('ATTR',n,got[0][2],'wanted',exp)
    if n=='line-layer3-named' and (b'Walls' not in b or b'Frame' not in b): bad+=1; print('names missing')
ATTR2=dict(red=12)
def chk(n,cond,msg):
    global bad,done
    done+=1
    if not cond: bad+=1; print('DIFF',n,msg)
chk('line-recoloured',rec('line-recoloured')[0][0][2]['colour']==12,'colour')
def texts(n):
    r=rec(n)[0]; return [(k,rc[96:96+struct.unpack_from('<H',rc,94)[0]].decode('cp852').rstrip('\0'),struct.unpack_from('<12f',rc,42)) for k,f,a,rc,t in r if k in(1,15)]
for n,want in {'text-base':'Text ABC 123','text-polish':'Zażółć gęślą jaźń - ĄĆĘŁŃóŚŹŻ','text-signs':'12° +0,5 × 3 ÷ 2 § u {} [] \\ | ~ @ # $ % ^ &','text-long':' '.join('w%03d'%i for i in range(40))[:78],'text-block-own-font':'First line\0\0Third line, after an empty one\0   indented by three'}.items():
    t=texts(n); y=95.75 if 'block' in n else 38.95
    chk(n,len(t)==1 and t[0][1]==want and same(t[0][2][6],20) and same(t[0][2][7],y) and same(t[0][2][3],3.5),(t and t[0][1],t and t[0][2][6:8]))
def hatches(n):
    return [(struct.unpack_from('<6f',rc,6)[:4],struct.unpack_from('<2f',rc,30),rc[38:46].split(b'\0')[0].decode('cp852')) for k,f,a,rc,t in rec(n)[0] if k==18]
for n,sc,an in [('hatch-base',1,0),('hatch-scale3',3,0),('hatch-angle45',1,45),('hatch-two-holes',1,0),('hatch-island',1,0)]:
    h=hatches(n); chk(n,len(h)==1 and same(h[0][1][0],sc) and same(h[0][1][1],an) and h[0][2]=='Kadrat',h)
names=[]
for i in range(1,8):
    h=hatches(f'hatch-patterns-{i}'); chk(f'hatch-patterns-{i}',len(h)==12 and all(same(x[0][2]-x[0][0],25) for x in h),len(h)); names+=[x[2] for x in h]
print('patterns',len(names),'different',len(set(names)))
def syms(n,ext='PRT'):
    return [(struct.unpack_from('<4f',rc,6),rc[104:104+64].split(b'\0')[0].decode('cp852'),t) for k,f,a,rc,t in rec(n,ext)[0] if k==16]
for n,sc,an,x,y,m in [('symbol-placed',1,0,40,40,'FLAG'),('symbol-turned-30-scale-2',2,30,40,40,'FLAG'),('symbol-mirrored',-1,180,160,40,'FLAG'),('symbol-nested',1,0,60,40,'PAIR')]:
    q=syms(n); chk(n,len(q)==1 and same(q[0][0][0],sc) and same(q[0][0][1],math.radians(an),True) and same(q[0][0][2],x) and same(q[0][0][3],y) and q[0][1]==f'C:\\F\\{m}.MAC',q)
for n,count in (('FLAG',3),('PAIR',6)):
    r=rec(n,'MAC')[0]; chk(n+'.MAC',r[0][0]==0 and sum(g[0]==3 for g in r)==count and len(r)==count+1,[g[0] for g in r])
allf=[f for f in os.listdir(D) if f.endswith(('.PRT','.MAC'))]
for f in allf: rec(f[:-4],f[-3:])
print(len(allf),'files walked to their last byte')
print(done,'checked,',bad,'differ')
