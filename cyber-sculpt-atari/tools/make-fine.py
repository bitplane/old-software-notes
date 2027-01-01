#!/usr/bin/env python3
"""make-fine.py : how new/testdata/fine was made. The helpers, then the steps of each batch, as they were run in the box (display :491,
work folder ~/work/cyber-sculpt-atari, with drive.py and start.sh copied to its s/ folder and their display and folder changed).
Each step run starts at the program's empty main screen. fbox.gray, fbox2.gray and univ.gray are crops of the screen (the "Filename:" label of
the two file boxes and the Save button of the universe warning) used to wait for them. A record to take steps from, not one unattended run."""
import os,sys,time
H=os.path.expanduser('~/work/cyber-sculpt-atari')
sys.path.insert(0,H+'/s')
from drive import do
def d(*c):
    for s in c:
        for w in s.split(): do(w)
W=lambda t: time.sleep(t)
BTN={}
rows={'active drag hdrag vdrag':47,'vertex rotate hskew vskew':64,'face bend mirror center':81,'scale hscale vscale scale3':98,
      'edge const split oneline':115,'attach detach glue color':132,'delete delfc flip twoway':149}
for names,y in rows.items():
    for x,n in zip((420,476,533,591),names.split()): BTN[n]=(x,y)
for names,y in {'all vsel lsel one':217,'none fsel osel many':234,'snap grid coords global':268}.items():
    for x,n in zip((420,476,533,591),names.split()): BTN[n]=(x,y)
BTN.update(z1=(515,302),z2=(533,302),z4=(550,302),ft=(405,319),bk=(445,319),lf=(480,319),rt=(520,319),top=(562,319),bot=(598,319),hide=(534,336),unhide=(590,336),exit=(510,353))
def b(n,w=1.5): x,y=BTN[n]; d(f'c:{x},{y}'); W(w)
def field(x,y,t): d(f'c:{x},{y}'); W(.3); do('k:Escape'); W(.3); do('t:'+str(t)); W(.3)
def menu(title,y,x=118,w=2.5):
    mx={'file':87,'tools':139,'object':199}[title]
    d(f'm:{mx},8'); W(1); d(f'c:{x},{y}'); W(w)
def editor(): menu('tools',27,160,4)
def new(): menu('file',27,118,2); do('k:Return'); W(2); d('c:400,380'); W(.5)
def active(name):
    'create (or pick, by position) the active object'
    b('active',2); field(350,297,name); d('c:280,329'); W(2.5)
def pick(i=0): b('active',2); d(f'c:{48+i*0},{121+i*16}'); W(.5); d('c:280,329'); W(2.5)
def verts(*pts):
    d('d:420,64'); W(2.5)
    for x,y,z in pts:
        d('c:360,193'); W(.25); do('k:Escape'); W(.25); do(f't:{x}'); do('k:Down'); W(.25); do('k:Escape'); W(.25); do(f't:{y}'); do('k:Down'); W(.25)
        do('k:Escape'); W(.25); do(f't:{z}'); W(.25); do('k:Return'); W(1)
    d('c:364,256'); W(2)
def scr(p): x,y,z=p; return (round(198+x/32), round(200-z/32))
def face(*pts):
    b('face',1)
    for p in pts:
        x,y=scr(p); d(f'c:{x},{y}'); W(.8)
    W(1)
def filebox():
    'the "Filename:" label of the file box; it can take seconds to appear'
    # the label sits two pixels apart in the menu's box and in the editors' boxes
    for x in (332,334,336,338):
        g=pix(x,182,80,11)
        if g==open(H+'/s/fbox.gray','rb').read() or g==open(H+'/s/fbox2.gray','rb').read(): return True
    return False
def filedialog(y,fn,btn=None):
    if btn: d(btn); W(1)
    else: menu('file',y,118,1)
    for i in range(40):
        if filebox(): break
        if pix(240,222,76,24)==open(H+'/s/univ.gray','rb').read(): shot('universe'); d('c:277,233'); print('universe warning for',fn)
        W(.5)
    else: raise SystemExit('no file box for '+fn)
    W(2); do('k:Escape'); W(1.5); do('t:'+fn); W(1.5); shot('fb'); do('k:Return'); W(2)
    for i in range(30):
        if not filebox(): break
        W(.5)
    else: raise SystemExit('file box stays open for '+fn)
    W(1.5)
def save(fn):
    p=H+'/c/'+fn; old=os.path.getmtime(p) if os.path.exists(p) else 0
    filedialog(75,fn)
    for i in range(20):
        if os.path.exists(p) and os.path.getmtime(p)>old: return
        W(.5)
    shot('fail'); raise SystemExit('not saved '+fn)
def load(fn): filedialog(43,fn)
def shot(n): do('m:395,390'); W(.4); do('s:'+n)
def ctrl_box(x1,y1,x2,y2): d('kd:Control_L'); W(.4); d(f'g:{x1},{y1},{x2},{y2}'); W(1.2); d('ku:Control_L'); W(1)
def ctrl_click(x,y): d('kd:Control_L'); W(.4); d(f'c:{x},{y}'); W(1.2); d('ku:Control_L'); W(1)

def start(name):
    new(); editor(); active(name)
def finish(fn,names=None):
    shot('e_'+fn); save(fn+'.3D2'); b('exit',2.5)
    from dump import read
    got=[o[0] for o in read(H+'/c/'+fn+'.3D2')[1]]
    if got!=(names or [fn]): raise SystemExit(f'{fn}: objects {got}')
    print('made',fn,flush=True)
A,B,C,D=(-3200,0,-3200),(3200,0,-3200),(0,0,3200),(5440,0,3200)
def tri(name):
    start(name); verts(A,B,C); face(A,B,C)
def mid(p,q): return scr(tuple((i+j)/2 for i,j in zip(p,q)))

def pix(x,y,w,h):
    import subprocess
    return subprocess.run(['import','-display',':491','-window','root','-crop',f'{w}x{h}+{x}+{y}','+repage','-depth','8','gray:-'],capture_output=True,check=True).stdout
def alerting(ref): return pix(248,189,92,11)!=ref

def colour(k):
    'in the Face Color box, k = row from the top (0 = shade 15 ... 14 = shade 1)'
    b('color',2.5); d(f'c:323,{round(96+15.9*k)}'); W(.8); d('c:275,353'); W(2.5)
def selface(*pts): ctrl_click(*scr(tuple(sum(c)/3 for c in zip(*pts))))
E,F,G=(-4800,0,1600),(-3200,0,1600),(-4000,0,3200)

def ctrl_two(p,q):
    d('kd:Control_L'); W(.4); d(f'c:{p[0]},{p[1]}'); W(1); d(f'c:{q[0]},{q[1]}'); W(1); d('ku:Control_L'); W(1)

def tsave(fn,btn='c:534,336'):
    p=H+'/c/'+fn; old=os.path.getmtime(p) if os.path.exists(p) else 0
    filedialog(0,fn,btn)
    for i in range(20):
        if os.path.exists(p) and os.path.getmtime(p)>old: print('made',fn,flush=True); return
        W(.5)
    shot('fail'); raise SystemExit('not saved '+fn)
def sp(x,y): return (197+x//32, 200-y//32)
def poly(pts,close=True):
    for x,y in pts:
        a=sp(x,y); d(f'p:{a[0]},{a[1]}')
    if close: a=sp(*pts[-1]); d(f'r:{a[0]},{a[1]}')
def clear(): d('c:591,336'); W(1.5); do('k:Return'); W(2)
def tool(y): menu('tools',y,160,4)
SQ=[(-1600,-1600),(1600,-1600),(1600,1600),(-1600,1600)]
HOLE=[(-640,-640),(640,-640),(640,640),(-640,640)]

def panel(): tool(75); d('c:448,353'); W(4)
def name_in(x,y,n): field(x,y,n)
def extrude(name,clicks=(),fn=None,names=None,shotname=None):
    'open the Extrude panel, click the given places, name the object, make it, save it'
    new(); panel()
    for c in clicks: d(f'c:{c[0]},{c[1]}'); W(.6)
    field(180,297,name); shot('p_'+name); d('c:180,329'); W(5)
    save((fn or name)+'.3D2')
    from dump import read
    got=[o[0] for o in read(H+'/c/'+(fn or name)+'.3D2')[1]]
    if got!=(names or [name]): raise SystemExit(f'{name}: objects {got}')
    print('made',name,flush=True)
CAPS,CAPE,OFF,LIN,PATH=(143,121),(143,137),(143,169),(143,185),(143,233)
SEGUP,SEGDN,LENUP,LENDN,LENBIG=(551,265),(359,265),(551,297),(359,297),(470,297)
CCW,CW,DEGBIG=(447,217),(343,217),(450,185)

def spin(name,clicks=()):
    new(); tool(59); d('c:448,353'); W(4)
    for c in clicks: d(f'c:{c[0]},{c[1]}'); W(.6)
    field(180,293,name); shot('p_'+name); d('c:170,325'); W(5); save(name+'.3D2')
    from dump import read
    got=[o[0] for o in read(H+'/c/'+name+'.3D2')[1]]
    if got!=[name]: raise SystemExit(f'{name}: objects {got}')
    print('made',name,flush=True)

# ---- batch b7 ----
STEPS_b7 = r"""
do('k:Return'); W(3); d('c:510,353'); W(2)
def pts(name,*p):
    start(name); verts(*p); finish(name)
pts('EXTREME',(5600,5600,5600),(-5600,-5600,-5600),(5600,-5600,0),(-1,1,-7),(0,0,0))
tri('TRI'); finish('TRI')
tri('TRICON1'); b('lsel'); ctrl_click(*mid(A,B)); b('const',3); finish('TRICON1'); b('vsel',1)
tri('TRICON3'); b('all'); b('const',3); finish('TRICON3')
start('QUAD'); verts(A,B,C,D); face(A,B,C); face(B,D,C); finish('QUAD')
start('QUADCON'); verts(A,B,C,D); face(A,B,C); face(B,D,C); b('lsel'); ctrl_click(*mid(B,C)); b('const',3); finish('QUADCON'); b('vsel',1)
tri('TRISPLIT'); b('lsel'); ctrl_click(*mid(A,B)); b('split',3); finish('TRISPLIT'); b('vsel',1)
"""

# ---- batch c ----
STEPS_c = r"""
def sel(mode): b(mode,1)
tri('TRIEDGE1'); sel('lsel'); ctrl_click(*mid(A,B)); b('edge',3); finish('TRIEDGE1'); sel('vsel')
tri('TRIEDGE3'); b('all'); b('edge',3); finish('TRIEDGE3')
def quad(n): start(n); verts(A,B,C,D); face(A,B,C); face(B,D,C)
quad('QUAD'); finish('QUAD')
quad('QUADOUT'); b('all'); b('edge',3); sel('lsel'); ctrl_click(*mid(B,C)); b('const',3); finish('QUADOUT'); sel('vsel')
tri('TRISPLIT'); sel('lsel'); ctrl_click(*mid(A,B)); b('split',3); finish('TRISPLIT'); sel('vsel')
tri('COLPROBE'); sel('fsel'); ctrl_click(*scr((0,0,-1600))); shot('facesel'); b('color',3); shot('colbox')
"""

# ---- batch d ----
STEPS_d = r"""
d('c:323,319'); W(.8); d('c:275,353'); W(2.5); shot('colafter'); b('exit',2.5)
def sel(mode): b(mode,1)
tri('TRICOL1'); sel('fsel'); selface(A,B,C); colour(14); finish('TRICOL1'); sel('vsel')
tri('TRICOL8'); sel('fsel'); selface(A,B,C); colour(7); finish('TRICOL8'); sel('vsel')
start('TRI1'); verts(A,B,C); face(A,B,C); active('TRI2'); verts(E,F,G); face(E,F,G); shot('e_TWOOBJ'); save('TWOOBJ.3D2'); b('exit',2.5)
menu('object',27,230,3); shot('viewbox')
"""

# ---- batch d2 ----
STEPS_d2 = r"""
d('c:136,121'); W(.8); shot('viewoff'); d('c:279,329'); W(2.5); save('OBJHIDE.3D2')
menu('object',27,230,3); d('c:279,297'); W(.8); d('c:279,329'); W(2.5)
menu('object',43,230,3); shot('killbox'); d('c:136,121'); W(1); d('c:279,329'); W(3); shot('killconf')
"""

# ---- batch d3 ----
STEPS_d3 = r"""
do('k:Return'); W(3); save('KILLED.3D2')
new()
start('VERTHIDE'); verts(A,B,C,D); face(A,B,C); face(B,D,C); b('vsel',1); x,y=scr(D); ctrl_box(x-14,y-14,x+14,y+14); shot('vh0'); b('hide',3); finish('VERTHIDE')
start('TRI1'); verts(A,B,C); face(A,B,C); active('TRI2'); verts(E,F,G); face(E,F,G); b('attach',3); shot('attachbox')
"""

# ---- batch d4 ----
STEPS_d4 = r"""
d('c:48,121'); W(.8); d('c:120,121'); W(.8); field(350,297,'BOTH'); shot('att2'); d('c:280,329'); W(3); shot('att3'); save('ATTACH.3D2'); b('exit',2.5)
new()
start('QUADDET'); verts(A,B,C,D); face(A,B,C); face(B,D,C); b('fsel',1); selface(B,D,C); b('detach',3); shot('detbox')
"""

# ---- batch d5 ----
STEPS_d5 = r"""
d('c:380,209'); W(.8); do('t:HALF'); W(1); d('c:275,241'); W(3); finish('QUADDET',['QUADDET','HALF'])
new()
tri('Ab 1-x.z'); finish('NAMES') if False else None
shot('e_NAMES'); save('NAMES.3D2'); b('exit',2.5)
new()
start('GLUED'); verts(A,B,C,E,F,G); face(A,B,C); face(E,F,G); b('lsel',1); ctrl_two(mid(C,A),mid(F,G)); shot('gluesel'); b('glue',3); finish('GLUED'); b('vsel',1)
"""

# ---- batch d6 ----
STEPS_d6 = r"""
do('k:Return'); W(1); b('exit',2.5); new()
P=[(-3200,0,-1600),(-1600,0,-1600),(-1600,0,1600)]; Q=[(1600,0,-1600),(3200,0,-1600),(1600,0,1600)]
start('GLUEBASE'); verts(*P,*Q); face(*P); face(*Q); finish('GLUEBASE')
b('exit',1) if False else None
editor(); pick(0); b('vsel',1); b('vertex',1); ctrl_box(138,138,258,262); shot('gluesel'); b('glue',4); shot('glued'); save('GLUED.3D2'); b('exit',2.5)
new()
tri('ONELINE'); b('lsel',1); ctrl_click(*mid(A,B)); b('split',3); b('vsel',1); b('vertex',1); ctrl_box(86,290,312,320); shot('onesel'); b('oneline',4); shot('oned'); save('ONELINE.3D2'); b('exit',2.5)
"""

# ---- batch e2 ----
STEPS_e2 = r"""
clear(); poly([(3200,1600)],False); do('k:Return'); W(2); tsave('TPOINT.TMP'); clear()
poly([(-3200,0),(3200,1600)]); tsave('TLINE.TMP'); clear()
poly(SQ); tsave('TSQUARE.TMP')
poly(HOLE); shot('t_hole'); tsave('THOLE.TMP')
d('c:448,353'); W(4); shot('panel')
"""

# ---- batch f ----
STEPS_f = r"""
extrude('EXHOLE')
extrude('EXNOCAP',[CAPS,CAPE])
extrude('EXCAPST',[CAPS])
extrude('EXCAPEND',[CAPS,CAPE])
extrude('EXSEG3',[CAPS,SEGUP,SEGUP])
extrude('EXLEN',[SEGDN,SEGDN,LENBIG])
"""

# ---- batch g ----
STEPS_g = r"""
D9=[(450,185)]*9
extrude('EXTWCW',[(375,297),SEGUP,SEGUP,SEGUP,LIN,CW]+D9)
extrude('EXTWCCW',[CCW])
extrude('EXTURN',[(327,185)]*0+[(372,185)]*9+[(535,153),SEGUP,SEGUP,SEGUP,SEGUP])
new(); panel(); d('c:143,201'); W(1); d('d:143,201'); W(3); shot('graph')
"""

# ---- batch h ----
STEPS_h = r"""
d('c:312,160'); W(1.5); shot('graph2'); d('c:528,313'); W(3)
field(180,297,'EXVTW'); shot('p_EXVTW'); d('c:180,329'); W(5); save('EXVTW.3D2'); print('made EXVTW',flush=True)
new(); tool(75); clear(); poly([(-1600,0),(1600,0)]); d('c:448,353'); W(4)
for c in [OFF]+[SEGDN]*8: d(f'c:{c[0]},{c[1]}'); W(.6)
field(180,297,'EXLINE'); shot('p_EXLINE'); d('c:180,329'); W(5); save('EXLINE.3D2'); print('made EXLINE',flush=True)
new(); tool(59); shot('spintmpl'); clear()
poly([(1024,-512),(2048,-512),(2048,512),(1024,512)]); shot('t_spin'); d('c:448,353'); W(5); shot('spanel')
"""

# ---- batch i ----
STEPS_i = r"""
SDN,SUP=(360,293),(550,293)
d('c:320,325'); W(3)
spin('SPRING4',[SDN]*6)
spin('SPRING8',[SUP]*4)
spin('SPPART',[(143,213),(328,165)]+[(470,197)]*18)
spin('SPNOCAP',[(320,229),(320,245)])
"""

# ---- batch j ----
STEPS_j = r"""
new(); tool(75); clear(); poly(SQ); d('c:419,217'); W(1.5); d('c:493,132'); W(3); shot('t_spline'); tsave('TSPLINE.TMP')
clear(); d('c:456,166'); W(3); shot('t_poly3'); tsave('TPOLY3.TMP')
d('c:448,353'); W(4); d('c:143,233'); W(1); d('d:143,233'); W(3); shot('pathed')
"""

# ---- batch k ----
STEPS_k = r"""
for p in ['100,300','170,150','260,300','330,120']: d('p:'+p)
shot('pa1'); d('c:431,137'); W(1.5); shot('pa2'); tsave('PLINEAR.PTH','c:495,169'); d('c:495,137'); W(2); shot('pa3'); tsave('PSPLINE.PTH','c:495,169')
d('c:495,89'); W(2); d('c:583,265'); W(.5); d('c:540,265'); W(.5); d('c:540,265'); W(1); shot('pa4'); tsave('PHEIGHT.PTH','c:495,169')
d('c:495,361'); W(3); shot('pa5')
"""

# ---- batch l ----
STEPS_l = r"""
d('c:143,233'); W(1); d('d:143,233'); W(3); d('c:431,89'); W(2)
for i in range(3): d('c:545,265'); W(.6)
for i in range(5): d('c:583,265'); W(.6)
shot('ph'); tsave('PHEIGHT.PTH','c:495,169'); d('c:495,361'); W(3)
d('c:468,329'); W(4); clear(); poly([(-320,-320),(320,-320),(320,320),(-320,320)]); d('c:448,353'); W(5); shot('p0')
"""

# ---- batch m ----
STEPS_m = r"""
for i in range(7): d('c:551,265'); W(.6)
field(180,297,'PEXCONT'); shot('p_PEXCONT'); d('c:180,329'); W(6); shot('after1'); save('PEXCONT.3D2'); print('made PEXCONT',flush=True)
new(); panel(); d('c:143,233'); W(1); d('d:143,233'); W(3); d('c:463,201'); W(2); shot('fx1'); d('c:495,361'); W(3); shot('fx2')
"""

# ---- batch n ----
STEPS_n = r"""
def go(name):
    field(180,297,name); d('c:180,329'); W(6); shot('after_'+name)
def keep(name):
    save(name+'.3D2'); print('made',name,flush=True)
go('PEXFIXED')
"""

# ---- batch o ----
STEPS_o = r"""
do('k:Return'); W(6); save('PEXFIXED.3D2'); print('made PEXFIXED',flush=True)
new(); panel(); d('c:143,233'); W(1); d('d:143,233'); W(3); d('c:527,201'); W(1)
for i in range(5): d('c:430,329'); W(.6)
shot('sc1'); d('c:495,361'); W(3); field(180,297,'PEXSCALE'); shot('p_PEXSCALE'); d('c:180,329'); W(6); save('PEXSCALE.3D2'); print('made PEXSCALE',flush=True)
"""

# ---- batch p ----
STEPS_p = r"""
new(); panel(); d('c:143,233'); W(1); d('d:143,233'); W(3); shot('ps'); tsave('PSCALE.PTH','c:495,169'); d('c:495,361'); W(3); d('c:323,329'); W(3)
"""

# ---- batch q2 ----
STEPS_q2 = r"""
for x in (120,500,320):
    d(f'g:59,169,{x},165'); W(2)
shot('sect2')
"""

# ---- batch q3 ----
STEPS_q3 = r"""
for x,px in ((93,475),(319,549),(546,456)):
    d(f'd:{x},169'); W(4); d(f'c:{px},166'); W(2.5); d('c:448,353'); W(4)
shot('sect3')
field(550,281,'SECT3'); tsave('SEC3.CS1','c:127,249'); W(1); d('c:255,313'); W(5); save('SECT3.3D2'); print('made SECT3',flush=True)
new(); tool(91); W(1); d('c:383,233'); W(1); field(550,281,'SECT3NC'); shot('sect4'); tsave('SEC3NC.CS1','c:127,249'); W(1); d('c:255,313'); W(5); save('SECT3NC.3D2'); print('made SECT3NC',flush=True)
"""

# ---- batch r ----
STEPS_r = r"""
def sphere(name,diam,sides,fn):
    field(365,169,name); field(365,201,diam); field(372,217,sides); shot('p_'+fn); d('c:276,249'); W(2.5); do('k:Return'); W(25); save(fn+'.3D2'); print('made',fn,flush=True)
new(); tool(125); W(1); d('c:260,163'); W(3)
sphere('OCTA',3000,4,'SPHOCT')
new(); editor()
for i in range(12):
    active('P%02d'%(i+1)); verts((-2750+500*i,0,100*i))
finish('MANY12',['P%02d'%(i+1) for i in range(12)])
"""
