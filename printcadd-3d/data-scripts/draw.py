# draw.py: makes the drawings named in $ONLY, one after another; run through run.py with the program running
import os,time
def newd(name,unit='" .001',area=20,grid_=1):
    if 'La=' in top(): s.cad('e'); s.still()
    s.k('Alt_L+f',.5); s.key('c'); s.still(); s.key('d'); s.wait('Drawing name'); s.type(name+'\n'); s.still()
    if 'exists' in s.wait('exists','measurement'): s.key('o')
    s.wait('measurement'); time.sleep(.8)
    for i in range(45): s.key('Up'); time.sleep(.06)
    s.still(); s.pick(unit)
    s.wait('longest'); s.type(f'{area}\n'); s.window()
    for a in 'XYZ': s.wait(a+' axis'); s.type(f'{grid_}\n')
    s.still(); s.edit(); s.still()
def pen1(k,l): s.pen(k,l)
def rect(a=(-6,-4,0),b=(6,4,0)): s.shape('r',a,b)
def layer(n): s.cad('a','c'); s.still(); s.type(n+'\n'); s.still(); s.wait('La=')
def choose(a,b,i):
    """a menu with a list of layers: takes row i (0 = first)"""
    s.cad(a,b); time.sleep(.5); s.still()
    for k in range(6): s.key('Up'); time.sleep(.1)
    for k in range(i): s.key('Down'); time.sleep(.1)
    s.key('Return'); s.still()
def grp(k,*P,**o):
    s.group(k,add=list(P),**o)
def words1(k,t,*P,size=2,font='STANDARD'):
    s.font(font); s.scale('t','t',size,size); s.text(k,t,*P)
D_={}
def dr(f): D_[f.__name__.rstrip('_').upper()]=f; return f
def font2(name):
    s.cad('t','f'); s.wait('font style'); s.still()
    for i in range(8):
        if (high(None,1)[0] or '').startswith(name): break
        s.key('Up' if i<5 else 'Down'); time.sleep(.2)
    else:
        for i in range(8):
            if (high(None,1)[0] or '').startswith(name): break
            s.key('Down'); time.sleep(.2)
    assert (high(None,1)[0] or '').startswith(name),high(None,1)
    s.key('Return'); s.still(); s.wait('La=')
def words1(k,t,*P,size=2,font='STANDARD'):
    font2(font); s.scale('t','t',size,size); s.text(k,t,*P)
