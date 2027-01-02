import sys,os,time,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from rig import *
J=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def txt(box=(0,0,640,512)): return [w for w,px,py,c in amiga.read(None,box)]
def status(): return ' '.join(txt((0,0,560,90)))
def prompt(): return " ".join(txt((266,60,532,84)))
def title(): return ' '.join(w for w,px,py,c in amiga.read(None,(0,0,640,512)) if '|' in w or '.mc' in w or '.v1' in w or '.dxf' in w)
def lab(t,dx,exact=False):
    p=find(t,exact=exact)
    if not p: raise SystemExit('no '+t+': '+str(txt()[:50]))
    return p[0]+dx, ys(p[1])
def button(t,exact=True,wait=.6):
    p=find(t,exact=exact)
    if not p: raise SystemExit('no button '+t+': '+str(txt()[:50]))
    click(p[0],ys(p[1]),wait=wait)
def field(px,py,v,enter=False):
    click(px,py); time.sleep(.2); combo('Super_R','x'); typ(v)
    if enter: key('Return'); time.sleep(.8)
def pt(X,Y):
    field(100,23,str(X)); field(222,23,str(Y),enter=True)
def cmd(s,wait=.8): mv(250,150); typ(s); time.sleep(wait)
def new(name,scale=None):
    cmd('ne',1.5)
    field(*lab('Name',90),name)
    if scale: field(*lab('stab',120),scale)
    button('OK',wait=2)
def esc_old(): pass
def dialog_open(t): return find(t) is not None
def finish(head,n=30):
    for i in range(n):
        t=txt()
        if 'Ja' in t: button('Ja',wait=1.0); continue
        if not any(head in w for w in t): return
        time.sleep(.6)
    raise SystemExit('dialog stays '+head+' '+str(t[:40]))
def save(fn,fmt='MaxonCAD 2.0'):
    cmd('sa',1.5)
    field(*lab('Pfad',80),'Work:',enter=True)
    field(*lab('Name',80),fn)
    button(fmt,exact=False,wait=.4); button('Speichern',wait=2.5)
    finish('Fileformat')
def pic(name):
    cmd('x',2.0); mv(620,250); time.sleep(.8); shot(name)
import rig as _R
def _key(k):
    x('keydown',k); time.sleep(.05); x('keyup',k); time.sleep(.06)
_R.key=_key; key=_key
def isopen(t): return any(t in w for w in txt())
def waitgone(t,n=30):
    for i in range(n):
        time.sleep(.7)
        if not isopen(t): return True
    return False
def dl(cmdk,head):
    cmd(cmdk,1.5)
    for i in range(10):
        if isopen(head): return
        time.sleep(.7)
    raise SystemExit('no dialog '+head+' '+str(txt()[:40]))
IFFX=225
def named(x,y,v):
    field(x,y,v,enter=True); mv(600,240); time.sleep(.5)
    if not any(v[-12:] in w for w in txt()): raise SystemExit('field not filled '+v+' '+str(txt()[:40]))
def eps(fn,btn='EPS Ausgabe'):
    dl('pc','Postscript - Ausgabe'); named(362,40,'Work:'+fn); button(btn,wait=1.5); finish('Postscript - Aus')
def ps(fn): eps(fn,'Postscript Ausgabe')
def raster(fn,btn):
    dl('if','IFF/TIFF - Ausgabe'); p=find('Datei',exact=True); named(IFFX,ys(p[1]),'Work:'+fn)
    button('mittiger Au',exact=False,wait=.3); button(btn,wait=1.5); finish('IFF/TIFF - Aus')
def hpgl(fn):
    dl('pt','Zeichnung plotten'); button('Plotterparameter...',exact=False,wait=1.0)
    named(380,29,'Work:'+fn); button('OK',wait=1.0); button('Plotten',wait=1.5); finish('Zeichnung plotten')
def exports(n):
    eps(n+'.eps'); ps(n+'.ps'); hpgl(n+'.hpgl'); raster(n+'.iff','IFF Ausgabe'); raster(n+'.tif','TIFF Ausgabe')
def all3(n):
    save(n+'.v1','MaxonCAD 1.x'); save(n+'.dxf','DXF-Format'); save(n+'.mcdraw')
def out(n,pics=True):
    t0=time.time(); all3(n); exports(n); 
    if pics: pic(n)
    have=[e for e in ('mcdraw','v1','dxf','eps','ps','hpgl','iff','tif') if os.path.exists(J+'/amiga/results/'+n+'.'+e)]
    print(n,len(have),int(time.time()-t0),'s','' if len(have)==8 else have,flush=True)
def P(X,Y): return ((36+5.06*X)/2, (168-5.06*Y)/4)
def at(X,Y,wait=.5): click(*P(X,Y),wait=wait)
def close():
    click(9,16,wait=1.5)
    t=txt()
    if 'Ja' in t: button('Ja',wait=1.5)
def pens(c='c1',m='m1',d='d1'):
    for k in (c,m,d): cmd(k,.5)
def stat():
    cmd('si',1.5); t=txt((0,0,640,512)); button('OK',wait=.8); return t
def leave():
    """out of an active number or text field"""
    key('Return'); time.sleep(.5)

# ---- faster hands: one xdotool call, waits that look at the screen
def click(px,py,b=1,wait=.25,**k):
    X,Y=host(px,py); st['x'],st['y']=px,py
    x('mousemove',X,Y,'sleep','0.12','mousedown',b,'sleep','0.14','mouseup',b); time.sleep(wait)
def seq(t):
    a=[]
    for c in t:
        sh=c in SH or c.isupper(); c2=SH.get(c,c); k=NM.get(c2,c2.lower())
        if sh: a+=['keydown','Shift_L','sleep','0.05']
        a+=['keydown',k,'sleep','0.05','keyup',k,'sleep','0.05']
        if sh: a+=['keyup','Shift_L','sleep','0.04']
    return a
def typ(t,**k):
    if t: x(*seq(t))
    time.sleep(.1)
def key(k): x('keydown',k,'sleep','0.07','keyup',k,'sleep','0.07')
def combo(m,k): x('keydown',m,'sleep','0.08','keydown',k,'sleep','0.07','keyup',k,'sleep','0.07','keyup',m); time.sleep(.1)
def field(px,py,v,enter=False):
    click(px,py,wait=.15); combo('Super_R','x'); typ(v)
    if enter: key('Return'); time.sleep(.4)
def cmd(s,wait=.4): mv(250,150); time.sleep(.1); typ(s); time.sleep(wait)
def button(t,exact=True,wait=.4):
    p=find(t,exact=exact)
    if not p: 
        mv(600,240); time.sleep(.3); p=find(t,exact=exact)
    if not p: raise SystemExit('no button '+t+': '+str(txt()[:50]))
    click(p[0],ys(p[1]),wait=wait)
def seen(t): return any(t in w for w in txt())
def upto(t,present=True,n=600):
    for i in range(n):
        if not present and 'Ja' in txt(): button('Ja',wait=.6); time.sleep(.4); continue
        if seen(t)==present: return
        time.sleep(.2)
    raise SystemExit(('no ' if present else 'stays ')+t+' '+str(txt()[:40]))
def finish(head): time.sleep(.3); upto(head,False)
def dl(cmdk,head): cmd(cmdk,.2); upto(head); time.sleep(.3)
def lab(t,dx,exact=False):
    p=find(t,exact=exact)
    if not p: 
        mv(600,240); time.sleep(.3); p=find(t,exact=exact)
    if not p: raise SystemExit('no '+t+': '+str(txt()[:50]))
    return p[0]+dx, ys(p[1])
def new(name,scale=None):
    dl('ne','Neue Zeichnung'); field(*lab('Name',90),name)
    if scale: field(*lab('stab',120),scale)
    button('OK'); finish('Neue Zeichnung'); time.sleep(.3)
def save(fn,fmt='MaxonCAD 2.0'):
    dl('sa','Fileformat')
    if not seen('Work:'): field(*lab('Pfad',80),'Work:',enter=True); time.sleep(.3)
    field(*lab('Name',80),fn)
    button(fmt,exact=False,wait=.2); button('Speichern',wait=.5); finish('Fileformat'); time.sleep(.6)
def named(x_,y_,v):
    field(x_,y_,v,enter=True); mv(600,240); time.sleep(.2)
    if not seen(v[-10:]): raise SystemExit('field not filled '+v+' '+str(txt()[:40]))
def eps(fn,btn='EPS Ausgabe'):
    dl('pc','Postscript - Aus'); named(362,40,'Work:'+fn); button(btn,wait=.6); finish('Postscript - Aus')
def ps(fn): eps(fn,'Postscript Ausgabe')
def raster(fn,btn):
    dl('if','IFF/TIFF - Aus'); p=find('Datei',exact=True); named(IFFX,ys(p[1]),'Work:'+fn)
    button('mittiger Au',exact=False,wait=.2); button(btn,wait=.6); finish('IFF/TIFF - Aus')
def hpgl(fn):
    dl('pt','Zeichnung plotten'); button('Plotterparameter...',exact=False,wait=.3); upto('Plotterparameter',True)
    named(380,29,'Work:'+fn); button('OK',wait=.5); upto('Plotten'); button('Plotten',wait=.6); finish('Zeichnung plotten')
def pic(name):
    cmd('v',1.0); cmd('x',1.0); mv(620,250); time.sleep(.8); shot(name)
def close():
    click(9,16,wait=1.0)
    if 'Ja' in txt(): button('Ja',wait=1.0)
def pens(c='c1',m='m1',d='d1'):
    for k in (c,m,d): cmd(k,.2)
def pt(X,Y):
    field(100,23,str(X)); field(222,23,str(Y),enter=True)

def aside(fn):
    p=J+'/amiga/results/'+fn
    if os.path.exists(p): os.replace(p,J+'/old/'+fn)
_save,_eps,_raster,_hpgl=save,eps,raster,hpgl
def waitfile(fn):
    p=J+'/amiga/results/'+fn; n=-1
    for i in range(200):
        time.sleep(.7)
        if 'Ja' in txt() and 'Nein' in txt(): button('Ja',wait=.6); continue
        if os.path.exists(p):
            if n==os.path.getsize(p): return
            n=os.path.getsize(p); time.sleep(.8)
    raise SystemExit('no file '+fn+' '+str(txt()[:30]))
def save(fn,fmt='MaxonCAD 2.0'): aside(fn); _save(fn,fmt); waitfile(fn)
def eps(fn,btn='EPS Ausgabe'): aside(fn); _eps(fn,btn); waitfile(fn)
def raster(fn,btn): aside(fn); _raster(fn,btn); waitfile(fn)
def hpgl(fn): aside(fn); _hpgl(fn); waitfile(fn)
