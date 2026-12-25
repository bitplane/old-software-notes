"""sim.py - draws what Preview would, from the reader's geometry: used to choose viewer, lamp and floor. sim.render(scene file, viewer, lamp, lift, floor)"""
import sys,os,math,importlib.util
from PIL import Image,ImageDraw
P=os.path.expanduser('~/tmp/3d-editor-learn/tools/3d-editor.py'); sp=importlib.util.spec_from_file_location('r',P); r=importlib.util.module_from_spec(sp); sp.loader.exec_module(r)
def render(f,viewer,lamp,lift=0,floor=None,fcol=(100,95,85),kitchen=True,short=False):
    s=r.Scene(open(f,'rb').read()); F=[]
    if not kitchen: del s.objects[0][1][4]
    if short: e=s.objects[0][1][3]; e['points']=[(x,-150 if y==-300 else y,z) for x,y,z in e['points']]
    for e,c,pts,quads in s.flat():
        if e['kind']==4: continue
        for q in quads: F.append((s.colours[c]['diffuse'],[(x,y+lift,z) for x,y,z in (pts[i] for i in q)]))
    if floor: F.append((fcol,[(x,y+lift,z) for x,y,z in floor]))
    ax,ay,dist=viewer; sy,cy=math.sin(math.radians(ax)),math.cos(math.radians(ax)); sx,cx=math.sin(math.radians(ay)),math.cos(math.radians(ay))
    def dep(p): x,y,z=p; z=z*cy+x*sy; return z*cx-y*sx
    n=math.hypot(*lamp); L=[a/n for a in lamp]
    F.sort(key=lambda f:-sum(map(dep,f[1]))/4); im=Image.new('RGB',(640,512)); d=ImageDraw.Draw(im); dark=0; ext=[9e9,-9e9,9e9,-9e9]
    for col,q in F:
        a=[q[3][i]-q[0][i] for i in range(3)]; b=[q[1][i]-q[0][i] for i in range(3)]; N=(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]); m=math.hypot(*N)
        dot=abs(sum(x*y for x,y in zip(L,N)))/m if m else 0
        P2=[(lambda u:(320+u[0]/2,256-u[1]/2))(r.project('persp',viewer,p)) for p in q]
        if col!=fcol or not floor:
            for x,y in P2: ext=[min(ext[0],x),max(ext[1],x),min(ext[2],y),max(ext[3],y)]
        d.polygon(P2,fill=tuple(int(int(c*dot/100*15)*17) for c in col))
    return im,[round(v) for v in ext]
