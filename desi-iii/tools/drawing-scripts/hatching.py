def params(mode=None,angle=None,width=None,dist=None,shift=None):
    s.until('HATCHING PARAMETERS')
    for f,v in (('Mode',mode),('Angle',angle),('Line width',width),('Distance',dist),('Shift',shift)):
        if v: s.field(f); time.sleep(.5); print(f,[t for t in s.menu()][:16]) if f in ('Distance','Shift','Angle') and first else 0; s.pick(v,nth=0,scroll=True); time.sleep(.5)
    s.ok(); time.sleep(.7)
def closed(x,y,**k):
    s.back('Cross','Closed'); s.on_item(x,y); time.sleep(.3)
    if 'indicated' in s.say(): s.press(); time.sleep(.6)
    params(**k); step((x,y,k))
first=False
s.pick('1/',nth=0); time.sleep(.5); s.ok(); time.sleep(.6)
closed(210,175,mode='Single',width='5:',dist='Full')
shot('hatch')
s.cmd('line'); s.until('BEGIN POINT')
for a in ((30,250,100,250),(100,250,65,300),(65,300,30,250)): s.line(*a)
s.back('Cross','Definition'); step('area')
for a in ((65,250),(82,275),(48,275),(65,250)): s.take(*a); step(a)
s.press(3); time.sleep(.6); step('end'); shot('hatch2')
both('Hatch')
new('Texts')
s.cmd('text'); time.sleep(.6); step('text')
def style(size=None,font=None,way=None):
    s.window(s.top('text'),37,'TEXT'); time.sleep(.4)
    if first[0]: print(s.menu()); shot('t0',(200,300,922,768)); first[0]=0
    for f,v in (('Size',size),('Font',font),('Direction',way)):
        if v: s.field(f); time.sleep(.5); s.pick(v,nth=0,scroll=True) if not where() else 0; time.sleep(.5)
    s.ok(); time.sleep(.4)
first=[1]
style('3:','Roman','0')
s.write(50,50,'Roman 3',3); step('w'); shot('t1')
