# the practice wheel, timed. Run in two parts, with a pause between
import time as tm
T0=tm.time(); last=[T0]
def lap(n): t=tm.time(); print(f'{t-T0:6.1f} s  (+{t-last[0]:.1f}) {n}',flush=True); last[0]=t
new('Wheel2'); lap('new drawing')
s.pen(4,None); lap('pen 4')
s.line(329.5,215,434.8,214); lap('spoke edge 1'); s.line(329.5,205,434.8,206); lap('spoke edge 2')
grp('320\\190','440\\230','300\\210',('translate','copy','rotate','repeated'),n='11',angle='30',then=('300.001\\210',),name='v1'); lap('11 more spokes'); off()
s.pen(6,None); lap('pen 6')
def ring(r,what='Circle'):
    if 'CENTRE' not in s.say(): s.back('Circle arcs','Centre + Point')
    con('300\\210',f'{300+r}\\210','Circle')
ring(150); lap('rim 1'); ring(135); lap('rim 2'); ring(30); lap('hub'); ring(12); lap('axle'); off(); shot('v2')

# --- second part
import time as tm
T0=tm.time(); last=[T0]
def lap(n): t=tm.time(); print(f'{t-T0:6.1f} s  (+{t-last[0]:.1f}) {n}',flush=True); last[0]=t
def params(mode=None,angle=None,width=None,dist=None,shift=None):
    s.until('HATCHING PARAMETERS')
    for f,v in (('Mode',mode),('Angle',angle),('Line width',width),('Distance',dist),('Shift',shift)):
        if v: s.field(f); time.sleep(.5); print(f,[t for t in s.menu()][:16]); s.pick(v,nth=0,scroll=True); time.sleep(.5)
    s.ok(); time.sleep(.7)
def closed(x,y,**k):
    s.back('Cross','Closed'); s.on_item(x,y); time.sleep(.3)
    if 'indicated' in s.say(): s.press(); time.sleep(.6)
    params(**k); step((x,y,k))
first=False
closed(300,222,mode='Single',width='4:',dist='Full'); lap('axle filled'); off()
s.cmd('text'); time.sleep(.8); s.at('300\\20'); s.until('RELATIVE'); time.sleep(1); X,Y=s.px(300,20); a,b=s.ZONES[5]; s.click(X+a,Y+b); time.sleep(1.2); s.type('CART WHEEL\n'); time.sleep(.6); lap('title'); off()
s.back('Dimensions'); s.pick('Linear'); time.sleep(.6); s.pick('XXXXX'); time.sleep(.5); s.at('150\\210','150\\210','450\\210','300\\395'); time.sleep(.7); s.pick('+7',scroll=True); time.sleep(.7); s.pick('Left and'); time.sleep(.7); s.type('\n'); time.sleep(.8); lap('dimension'); off(); shot('v3')
s.cmd('tasks'); time.sleep(1); both('Wheel2')
