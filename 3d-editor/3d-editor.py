#!/usr/bin/env python3
"""3d-editor.py FILE... - reads scenes of 3D Editor 2.x for Acorn RISC OS (file type 050) to the last byte and lists them.
  -v         also every point, and leftover bytes that mean nothing
  -p VIEW OUT.png   (one FILE) draws it as the program does: persp, xy, yz, xz or iso, 2 units to a pixel at zoom 100
Anything unknown is reported on a line that starts with '!!'."""
import math,struct,sys
KIND={1:'plane',2:'matrix',3:'object',4:'lamp',5:'mesh',6:'tube',7:'bezier surface',8:'sweep',9:'extrusion',10:'two sided sweep',11:'profiled extrusion'}
def cstr(b): return b.split(b'\r')[0].decode('latin1')
class Scene:
    def __init__(s,b):
        s.odd=[]; s.left=[]
        if b[:8]!=b'3DEditor': raise ValueError('not a 3D Editor file')
        s.filever,s.progver,ilen,clen,m1,s.zoom,*s.viewer=struct.unpack('<9i',b[8:44])
        if m1!=-1: s.odd.append(f'word at 24 is {m1}, not -1')
        if any(b[44:64]): s.odd.append('bytes 44-63 not 0: '+b[44:64].hex())
        if s.filever<204: s.odd.append(f'file version {s.filever}: items have 2 bytes less in front there (from the listing only), not read'); 
        n,=struct.unpack('<i',b[64:68]); p=68; tab=[]
        for i in range(n):
            o,c=struct.unpack('<iB',b[p:p+5]); nm=b[p+5:p+16]; tab.append((o,c,cstr(nm))); s.left.append(('object name',nm)); p+=16
        items=b[p:p+ilen]; p+=ilen; used=0; s.objects=[]
        for o,c,name in tab:
            ln,=struct.unpack('<i',items[o:o+4]); q=o+4; it=[]
            for k in range(c):
                kind,col=items[q],items[q+1]; pad=items[q+2:q+4]
                v=struct.unpack('<10i',items[q+4:q+44]); d=items[q+44:q+44+v[9]]; q+=44+v[9]
                e=dict(kind=kind,colour=None if col==255 else col,pos=v[:3],turn=v[3:6],scale=v[6:9])
                if any(pad): s.left.append((f'{name} item {k} bytes 2-3',pad))
                s.body(e,d); it.append(e)
            if q>o+ln: s.odd.append(f'object {name}: length {ln}, but its items end at {q-o}')
            elif q<o+ln: s.left.append((f'{name}, after its items',items[q:o+ln]))
            used+=ln; s.objects.append((name,it))
        if used!=ilen: s.odd.append(f'item data: {ilen} bytes, objects use {used}')
        if clen%60: s.odd.append(f'colour table of {clen} bytes')
        s.colours=[]
        for i in range(clen//60):
            r=b[p:p+60]; p+=60; v=r[20:32]; ix,sp,fl=struct.unpack('<iii',r[32:44])
            s.colours.append(dict(name=cstr(r[:20]),diffuse=tuple(v[:3]),transmit=tuple(v[3:6]),specular=tuple(v[6:9]),mirror=tuple(v[9:12]),index=ix/1000,coef=sp/1000,smooth=fl))
            s.left.append((f'colour {i} name',r[:20]))
            if any(r[44:]): s.left.append((f'colour {i} bytes 44-59',r[44:]))
            if fl not in(0,1): s.left.append((f'colour {i} surface type, neither 0 nor 1',r[40:44]))
        if p!=len(b): s.odd.append(f'{len(b)-p} bytes after the end')
        for nm,it in s.objects:
            for e in it:
                if e['colour'] is not None and e['colour']>=len(s.colours): s.odd.append(f"{nm}: colour {e['colour']} isn't in the table")
    def body(s,e,d):
        k=e['kind']; pts=lambda n,o: [struct.unpack('<3i',d[o+12*i:o+12*i+12]) for i in range(n)]
        if k==1:
            e['points']=pts(4,0); e['quads']=[(0,1,2,3)]; need=48
        elif k in(2,8,9,10,11):
            w,h=struct.unpack('<2i',d[:8]); e['size']=(w,h); e['points']=pts((w+1)*(h+1),8); need=8+12*(w+1)*(h+1)
            e['quads']=[(y*(w+1)+x,y*(w+1)+x+1,(y+1)*(w+1)+x+1,(y+1)*(w+1)+x) for y in range(h) for x in range(w)]
        elif k==5:
            n,m=struct.unpack('<2i',d[:8]); n+=1; m+=1; e['points']=pts(n,8); o=8+12*n; need=o+16*m
            e['quads']=[struct.unpack('<4i',d[o+16*i:o+16*i+16]) for i in range(m)]
            for q in e['quads']:
                if not all(0<=i<n for i in q): s.odd.append(f'mesh: plane uses point {q}, there are {n}')
        elif k==3: e['ref'],=struct.unpack('<i',d[:4]); need=4
        elif k==4:
            f=struct.unpack('<4B12i',d[:52]); need=52
            e.update(type=f[0]&15,flags=f[0]>>4,rgb=f[1:4],distance=f[4],radius=f[5],target=f[6:9],box=f[9:15],angle=f[15]/1000)
            if f[0]&15>2 or f[0]>>4 not in(0,2): s.odd.append(f'lamp type byte {f[0]:#x}')
        else: s.odd.append(f'item kind {k} ({KIND.get(k,"?")}), {len(d)} bytes, not known'); need=len(d)
        if need<len(d): s.left.append((KIND[k]+', after its data',d[need:]))
        if need>len(d): s.odd.append(f'{KIND.get(k,k)}: {len(d)} bytes, expected {need}')
    def flat(s,obj=0,pos=(0,0,0),turn=(0,0,0),scale=(1,1,1),col=None,depth=0):
        "every plane and lamp in place, by the program's own rule: places and angles are ADDED on the way down, scales multiplied"
        if depth>10: s.odd.append('objects nested more than 10 deep'); return
        for e in s.objects[obj][1]:
            p=[a+b for a,b in zip(pos,e['pos'])]; t=[a+b for a,b in zip(turn,e['turn'])]; g=[a*b/1000 for a,b in zip(scale,e['scale'])]
            c=e['colour'] if e['colour'] is not None else col
            if e['kind']==3: yield from s.flat(e['ref'],p,t,g,c,depth+1)
            elif e['kind']==4: yield e,c,[tuple(p),tuple(e['target'])],[]
            elif 'quads' in e: yield e,c,[place(q,p,t,g) for q in e['points']],e['quads']
def place(q,p,t,g):
    "stretch, then turn about X, then Y, then Z, then move; rounded to whole units, halves towards 0, like the program's exports"
    x,y,z=(a*b for a,b in zip(q,g)); sx,sy,sz=(math.sin(math.radians(a)) for a in t); cx,cy,cz=(math.cos(math.radians(a)) for a in t)
    y,z=y*cx+z*sx,z*cx-y*sx
    x,z=x*cy+z*sy,z*cy-x*sy
    x,y=x*cz-y*sz,x*sz+y*cz
    return tuple(int(math.copysign(math.ceil(abs(a+b)-.5),a+b)) for a,b in zip((x,y,z),p))
def project(kind,viewer,q):
    x,y,z=q
    if kind=='xy': return x,y
    if kind=='yz': return z,y
    if kind=='xz': return x,z
    if kind=='iso': return .707*x-.707*z,-.408*x+.816*y-.408*z
    ax,ay,dist=viewer; sy,cy=math.sin(math.radians(ax)),math.cos(math.radians(ax)); sx,cx=math.sin(math.radians(ay)),math.cos(math.radians(ay))
    x,z=x*cy-z*sy,z*cy+x*sy
    y,z=y*cx+z*sx,z*cx-y*sx
    f=DIST/(z-dist)*8
    return x*f,y*f
DIST=500
def show(s,name,verbose):
    print(f'{name}: file version {s.filever/100:.2f}, program {s.progver/100:.2f}, zoom {s.zoom}%, viewer {tuple(s.viewer)}')
    for i,c in enumerate(s.colours): print(f"  colour {i} {c['name']!r}: diffuse {c['diffuse']} mirror {c['mirror']} specular {c['specular']} coefficient {c['coef']:g} transmission {c['transmit']} index {c['index']:g} smooth {c['smooth']}")
    for i,(n,it) in enumerate(s.objects):
        print(f'  object {i} {n!r}, {len(it)} items')
        for k,e in enumerate(it):
            x=f"    {k} {KIND.get(e['kind'],e['kind'])}, colour {e['colour']}, at {e['pos']}"
            if any(e['turn']): x+=f", turned {e['turn']}"
            if set(e['scale'])!={1000}: x+=f", scale {tuple(a/1000 for a in e['scale'])}"
            if 'size' in e: x+=f", {e['size'][0]} by {e['size'][1]}"
            if e['kind']==5: x+=f", {len(e['points'])} points, {len(e['quads'])} planes"
            if e['kind']==3: x+=f" -> object {e['ref']} {s.objects[e['ref']][0]!r}"
            if e['kind']==4: x+=f", type {e['type']} flags {e['flags']} rgb {e['rgb']} distance {e['distance']} radius {e['radius']} towards {e['target']} angle {e['angle']:g} box {e['box']}"
            print(x)
            if verbose and 'points' in e:
                print('      points',*e['points'])
                if e['kind']==5: print('      planes',*e['quads'])
    if verbose:
        for w,b in s.left: print('   left',w,b)
    for o in s.odd: print('!!',o)
def picture(s,view,out):
    from PIL import Image,ImageDraw
    im=Image.new('RGB',(430,258),'white'); d=ImageDraw.Draw(im); z=s.zoom/200
    scr=lambda q: (lambda u: (215+u[0]*z,129-u[1]*z))(project(view,s.viewer,q))
    for e,c,pts,quads in s.flat():
        for q in quads: d.line([scr(pts[i]) for i in q]+[scr(pts[q[0]])],fill='black')
        if e['kind']==4:
            x,y=scr(pts[0]); r=6; d.rectangle((x-r,y-r,x+r,y+r),outline='black'); d.line((x-r,y-r,x+r,y+r),fill='black'); d.line((x-r,y+r,x+r,y-r),fill='black')
    im.save(out)
if __name__=='__main__':
    a=sys.argv[1:]; v='-v' in a; a=[i for i in a if i!='-v']; bad=0
    if a and a[0]=='-p': picture(Scene(open(a[3],'rb').read()),a[1],a[2]); sys.exit()
    for f in a:
        s=Scene(open(f,'rb').read()); list(s.flat()); show(s,f.split('/')[-1],v); bad+=bool(s.odd)
    print(len(a),'files,',bad,'with something odd')
