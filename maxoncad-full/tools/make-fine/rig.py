"""rig.py 'code' : drives MaxonCAD on :312 and (with take('name')) records stills and pointer paths for the edit.
Coordinates are pixels of the 640x512 (hires laced) Amiga screen."""
import os,sys,time,json,subprocess
os.environ['DISPLAY']=':551'
R=os.path.dirname(os.path.abspath(__file__)); J=os.path.dirname(R); sys.path.insert(0,R)
import amiga
from PIL import Image, ImageChops
import numpy as np
SX,SY=356,100
st=json.load(open(R+'/state.json')) if os.path.exists(R+'/state.json') else {'ky':4,'dx':5,'dy':2,'x':300,'y':100}
def save_state(): json.dump(st,open(R+'/state.json','w'))
def x(*a): subprocess.run(['xdotool',*map(str,a)],check=True,timeout=30)
def host(px,py): return int(round(SX+2*px+st['dx'])), int(round(SY+st['ky']*py+st['dy']))
def mv(px,py): x('mousemove',*host(px,py)); st['x'],st['y']=px,py
def grab(): return amiga.grab().crop((74,36,74+640,36+512)).resize((1280,1024),0)
def settle(mx=5.0,pause=.22,n=2):
    a=grab(); same=0; t=time.time()
    while time.time()-t<mx:
        time.sleep(pause); b=grab()
        same=same+1 if ImageChops.difference(a,b).getbbox() is None else 0
        a=b
        if same>=n: break
    return a
def words(box=(0,0,640,512)):
    k=4/st['ky']  # read() works on 640x512 picture coordinates
    return [(w,px,int(py/k) if False else py) for w,px,py,c in amiga.read(None,box)]
def find(t,box=(0,0,640,512),exact=False):
    """where a text is; letters hidden by the pointer may be missing"""
    ws=amiga.read(None,box)
    for w,px,py,c in ws:
        if (w.strip()==t if exact else t in w): return px+w.index(t)*8+4*len(t), py+4*amiga.K2
    if exact or len(t)<5: return None
    rows={}
    for w,px,py,c in ws:
        for i,ch in enumerate(w):
            if ch!=' ': rows.setdefault(py,{})[px+8*i]=ch
    best=None
    for py,r in rows.items():
        for x0 in {q-8*i for q in r for i in range(3)}:
            g=[r.get(x0+8*i,' ') for i in range(len(t))]; bad=sum(a!=' ' and a!=b for a,b in zip(g,t)); mis=sum(a==' '!=b for a,b in zip(g,t))
            if not bad and mis<=4 and mis<len(t)/3 and (best is None or mis<best[0]): best=(mis,x0+4*len(t),py+4*amiga.K2)
    return best and best[1:]
def ys(py): return py*2/st['ky']
def show(box=(0,0,640,512)):
    print([(w,px,int(ys(py))) for w,px,py,c in amiga.read(None,box)])
def hit(t,**k):
    p=find(t,**k)
    if not p: raise SystemExit('not found: '+t+' '+str([w[0] for w in amiga.read()][:80]))
    return p[0],ys(p[1]+0)
def shot(n='s',scale=True):
    im=grab(); im.save(f'{J}/amiga/shots/{n}.png')

# ---------------- recording
T=None
def take(name):
    global T
    d=f'{J}/rec/{name}'; os.makedirs(d,exist_ok=True)
    for f in os.listdir(d): os.remove(os.path.join(d,f))
    T={'d':d,'n':0,'ev':[]}
def flush():
    if T: json.dump(T['ev'],open(T['d']+'/events.json','w'))
def aside(px,py):
    """a second pointer place, to see what is under the pointer"""
    H=512/ (st['ky']/2)
    qx=px+48 if px<560 else px-48
    qy=py
    return qx,qy
def clean(q=None,wait=.0):
    """picture with the pointer taken out, and the pointer's own picture"""
    px,py=st['x'],st['y']
    time.sleep(wait); a=settle()
    qx,qy=q or aside(px,py)
    mv(qx,qy); b=settle(4,.22,1)
    mv(px,py)
    hx,hy=2*px,st['ky']*py
    box=(int(hx)-34,int(hy)-34,int(hx)+40,int(hy)+44)
    pa=a.crop(box); pb=b.crop(box)
    A=np.asarray(pa).astype(int); r,g,bl=A[...,0],A[...,1],A[...,2]
    colour=((r>180)&(g<110)&(bl<110))|((r>200)&(g>200)&(bl>150))|((r<50)&(g<50)&(bl<50))
    mask=(np.asarray(ImageChops.difference(pa,pb)).sum(2)>0)&colour
    spr=np.dstack([np.asarray(pa),(mask*255).astype(np.uint8)])
    pc=pa.copy(); pc.paste(pb,(0,0),Image.fromarray((mask*255).astype(np.uint8),'L'))
    c=a.copy(); c.paste(pc,box[:2])
    return c,Image.fromarray(spr,'RGBA')
def still(tag='',q=None,wait=0,path=False):
    if not T: return
    c,spr=clean(q,wait); n=T['n']; T['n']+=1
    c.save(f"{T['d']}/{n:03d}.png",compress_level=1); spr.save(f"{T['d']}/{n:03d}p.png")
    T['ev'].append({'k':'still','n':n,'x':st['x'],'y':st['y'],'tag':tag,'path':path}); flush()
def mark(m,**kw):
    if T: T['ev'].append({'k':'mark','m':m,**kw}); flush()
def go(px,py,band=0,tag=''):
    """move the pointer; band=N takes N pictures on the way, for rubber lines"""
    x0,y0=st['x'],st['y']
    if T:
        T['ev'].append({'k':'move','from':[x0,y0],'to':[px,py],'band':band}); flush()
        for i in range(1,band+1):
            e=i/(band+1); e=e*e*(3-2*e)
            mv(x0+(px-x0)*e,y0+(py-y0)*e); still(tag,path=True)
    mv(px,py)
def press(b=1): settle(3,.3,2); x('mousedown',b); time.sleep(.3); x('mouseup',b); time.sleep(.4)
def click(px,py,b=1,band=0,after=True,before=True,tag='',wait=.3):
    go(px,py,band)
    if before: still(tag+'pre')
    press(b)
    mark('click')
    time.sleep(wait)
    if after: still(tag+'post')
def key(k):
    x('keydown',k); time.sleep(.1); x('keyup',k); time.sleep(.12)
SH=dict(zip('~!@#$%^&*()_+{}|:"<>?','`1234567890-=[]\\;\',./'))
NM=dict(zip(' `-=[]\\;\',./','space grave minus equal bracketleft bracketright backslash semicolon apostrophe comma period slash'.split()))
def typ(t,each=False,tag='type'):
    for c in t:
        sh=c in SH or c.isupper(); c2=SH.get(c,c); k=NM.get(c2,c2.lower())
        if sh: x('keydown','Shift_L'); time.sleep(.08)
        key(k)
        if sh: x('keyup','Shift_L'); time.sleep(.05)
        if each: still(tag)
    time.sleep(.2)
def combo(mod,k):
    x('keydown',mod); time.sleep(.1); key(k); x('keyup',mod); time.sleep(.2)
BAR={'Zeichnung':30,'Ebene':96,'Symbole':150,'Zeichnen':222,'Bemaßung':300,'Bearbeiten':380,'Hilfen':468,'Einstellen':535}
def menu(top,item=None,sub=None,peek=False,tag='menu'):
    """hold the right button, walk to the command, release there; recorded as it goes"""
    bx=BAR[top]; go(bx,5); settle(3,.3,2); still(tag+'pre')
    x('mousedown',3); time.sleep(.8); settle(6,.4,2)
    try:
        still(tag+'open',q=(bx+30,5))
        def pos(t):
            p=find(t)
            if not p:
                mv(bx+38,4); settle(4,.3,2); p=find(t)
            if not p: raise SystemExit(f'no {t} in {top}: '+str([w[0] for w in amiga.read()][:80]))
            return p[0],ys(p[1])
        if item:
            ix,iy=pos(item); go(bx+10,iy); time.sleep(.1); go(ix,iy); time.sleep(.6); settle(5,.3,2); still(tag+'item',q=(ix+30,iy))
            if sub:
                sx,sy=pos(sub); go(sx,iy); go(sx,sy); time.sleep(.6); still(tag+'sub',q=(sx+30,sy))
        if peek: shot('menu'); show(); go(600,500/ (st['ky']/2))
    finally:
        x('mouseup',3); time.sleep(.5)
    mark('chosen')
def unslide():
    """the CAD screen back to the top, if a late click dragged it"""
    p=find('MaxonCAD 2.5')
    if p and p[1]>12:
        y=int(ys(p[1])); mv(200,y); time.sleep(1); x('mousedown',1); time.sleep(.6)
        for i in range(1,7): mv(200,int(y*(1-i/6))-(2 if i==6 else 0)); time.sleep(.4)
        x('mouseup',1); time.sleep(1.5)
if __name__=='__main__':
    try: exec(sys.argv[1] if sys.argv[1]!='-f' else open(sys.argv[2]).read())
    finally: save_state(); flush()
