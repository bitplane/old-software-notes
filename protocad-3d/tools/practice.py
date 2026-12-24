# practice.py - draws our practice drawings with the mouse and keyboard. Run through p: from practice import *; shapes(s,shot) and so on
from pc3d import *
def shapes(s,shot):
    """every command of the Draw menu, on six layers, with text"""
    s.fresh(); s.layer(1,name='Lines'); s.cmd('dl','20,20,0','100,20,0','100,60,40','20,60,40',esc=2); s.cmd('do','20,90,0','50,120,0','80,90,0','110,120,0',esc=2)
    s.layer(2,name='Closed'); s.cmd('db','140,20,0','220,70,0',esc=2); s.cmd('do','140,90,0','220,90,0','200,130,20','160,130,20','140,90,0',esc=2)
    s.layer(3,name='Round'); s.cmd('dc','280,45,0','305,45,0',esc=2); s.key('F9'); time.sleep(.3); s.keys('da'); s.pt(360,45); time.sleep(.3); s.pt(385,45); time.sleep(.3); s.move(8+400,400); time.sleep(.3); s.move(8+340,460-65); time.sleep(.5); s.press(); time.sleep(.5); s.esc(2); s.key('F9'); time.sleep(.3); s.esc(2)
    s.layer(4,name='Regular')
    for n,(x,y) in enumerate(((280,110),(340,110),(400,110),(460,110))): s.keys('dp'); s.key(str((3,5,6,9)[n])); time.sleep(.2); s.key('o'); time.sleep(.3); s.xy(f'{x},{y},0',f'{x+22},{y},0'); s.esc(2)
    s.layer(5,name='Curves'); s.cmd('de','20,170,0','120,170,0','70,250,0',esc=2); s.cmd('ds','150,170,0','190,230,30','230,170,0','270,230,-30','310,170,0',esc=2)
    s.layer(6,name='Words'); s.opts('dts',h=24,w=16,a=0); s.esc(2); s.keys('dtp'); s.xy('20,280,0'); s.type('Practice 123\n'); s.esc(2)
    s.opts('dts',h=20,w=15,a=30); s.esc(2); s.keys('dtp'); s.xy('340,170,0'); s.type('Tilted\n'); s.esc(2); s.opts('dts',h=20,w=15,a=0); s.esc(2)
    s.keys('iu'); s.esc(1); shot('p_shapes'); s.keep('SHAPES')
def solids(s,shot):
    """every command of the 3D menu, with open and closed ends"""
    s.fresh()
    def solid(layer,k,pts,**v):
        s.layer(layer); s.opts(k,**v); s.xy(*pts); s.esc(2)
    solid(1,'3s',('50,50,0','80,50,0'))
    solid(2,'3h',('130,50,0','160,50,0'),b=True); solid(2,'3h',('210,50,0','240,50,0'),s=True)
    solid(3,'3c',('290,50,0','315,50,0','290,50,60'),a=True,t=0); solid(3,'3c',('360,50,0','385,50,0','360,50,60'),a=True,t=0.5); solid(3,'3c',('430,50,0','455,50,0','430,50,60'),b=True,t=1)
    solid(4,'3p',('50,140,0','75,140,0','50,140,50'),b=True); solid(4,'3p',('130,140,0','155,140,0','130,140,50'),a=True); solid(4,'3p',('210,140,0','240,140,0','210,140,50'),w=True,t=8)
    s.layer(5); s.keys('3b'); s.xy('270,115,0','330,165,40'); s.esc(2)
    s.layer(6); s.keys('3m'); s.xy('360,115,0','460,115,20','460,165,0','360,165,30'); s.key('p'); s.type('6\n'); s.key('n'); s.type('4\n'); time.sleep(.2); shot('p_mesh'); s.key('o'); time.sleep(.4); s.esc(2)
    for i,k in enumerate('toid'): s.layer(7+i); s.keys('3o'+k); s.xy(f'{60+i*110},260,0',f'{95+i*110},260,0'); s.esc(2)
    s.keys('iu'); s.esc(1); shot('p_solids'); s.keep('SOLIDS')
def surfaces(s,shot):
    """revolve, extrude (plain, twisted and with a hole), sweep, skin, and a group inside a group"""
    s.fresh()
    s.layer(1); s.cmd('do','60,40,0','90,40,0','100,80,0','70,110,0','75,140,0',esc=2)
    s.keys('sr'); s.win('55,35,0','105,145,0'); time.sleep(.3); s.key('o'); time.sleep(.4); s.xy('60,40,0'); time.sleep(.5); s.esc(2); shot('s_rev')
    s.layer(2); s.cmd('db','150,40,0','230,110,0',esc=2); s.cmd('dc','175,75,0','190,75,0',esc=2); s.cmd('dc','212,75,0','222,75,0',esc=2)
    s.keys('sob'); s.win('145,35,0','235,115,0'); s.esc(2)
    s.keys('sx'); s.win('145,35,0','235,115,0'); time.sleep(.3); s.key('d'); s.type('1\n'); s.key('t'); s.type('0\n'); s.key('o'); time.sleep(.4); s.xy('150,40,0','150,40,30'); time.sleep(.5); s.esc(2); shot('s_plate')
    s.layer(3); s.keys('dp'); s.key('4'); time.sleep(.2); s.key('o'); time.sleep(.3); s.xy('300,75,0','330,75,0'); s.esc(2)
    s.keys('sx'); s.win('265,40,0','335,110,0'); time.sleep(.3); s.key('d'); s.type('12\n'); s.key('t'); s.type('90\n'); time.sleep(.2); shot('s_twopt'); s.key('o'); time.sleep(.4); s.xy('300,75,0','300,75,120'); time.sleep(.5); s.esc(2); shot('s_twist')
    s.layer(4); s.cmd('ds','60,200,0','60,200,60','120,260,90','180,260,30',esc=2); s.cmd('dc','60,200,0','72,200,0',esc=2)
    s.keys('ss'); s.win('170,250,0','190,270,0'); time.sleep(.3); s.win('40,195,0','55,205,0'); time.sleep(.4); s.key('d'); s.type('12\n'); s.key('t'); s.type('0\n'); time.sleep(.2); shot('s_swopt'); s.key('o'); time.sleep(.8); s.esc(2); shot('s_sweep')
    s.layer(5); s.cmd('ds','220,180,0','260,220,40','320,180,0',esc=2); s.cmd('ds','220,240,0','260,220,-40','320,240,60',esc=2); s.cmd('do','220,300,0','320,320,30',esc=2)
    s.keys('sk'); s.pick((222,182),(222,239),(270,310)); time.sleep(.3); s.key('o'); time.sleep(.8); s.esc(2); shot('s_skin')
    s.layer(6); s.cmd('db','380,40,0','410,70,0',esc=2); s.cmd('dc','440,55,0','455,55,0',esc=2); s.keys('sog'); s.win('375,35,0','460,75,0'); s.esc(2)
    s.cmd('db','380,90,0','410,120,0',esc=2); s.keys('sog'); s.win('375,35,0','460,125,0'); s.esc(2)
    s.keys('iu'); s.esc(1); s.keep('SURFACES')
def keep(s,n):
    """saves over an old file of the same name"""
    import os; p=f'{D}/c/PROTOCAD/{n}.PCF'; old=os.stat(p).st_ctime_ns if os.path.exists(p) else 0
    Pc3d.save(s,n); s.key('o'); time.sleep(1); s.esc(2)
    if not os.path.exists(p) or os.stat(p).st_ctime_ns==old: raise Problem(f'{n} was not saved')
Pc3d.keep=keep

def patch(s,shot):
    """a Patch over four joined edges. It has a drawing to itself because it spoils a render"""
    s.fresh()
    s.layer(6)
    for a in (('370,200,0','420,220,40','470,200,0'),('470,200,0','490,250,40','470,300,0'),('470,300,0','420,280,-30','370,300,0'),('370,300,0','350,250,0','370,200,0')): s.cmd('do',*a,esc=2)
    s.keys('sp'); s.pick((395,210),(480,225),(445,290),(360,225)); time.sleep(.6); s.esc(2); shot('s_patch')
    s.keys('iu'); s.esc(1); s.keep('PATCH')
def empty(s,shot):
    """nothing at all"""
    s.fresh(); s.keep('EMPTY')
def lines(s,shot):
    """five lines on layer 1: along x, y and z, slanted in the flat, and slanted in space, with parts of a unit and negative numbers"""
    s.fresh(); s.layer(1)
    for a in (('10,10,0','110,10,0'),('10,20,0','10,120,0'),('30,20,0','30,20,100'),('50,20,0','110,120,0'),('-12.5,-30.25,-40','62.5,-7.5,12.4')): s.cmd('dl',*a,esc=2)
    s.keys('iu'); s.esc(1); s.keep('LINES')
def layers(s,shot):
    """a line on each of ten layers. 8 is hidden and 9 protected at the end, and 10 has a name of 12 letters"""
    s.fresh()
    for n in range(1,11): s.layer(n,name='TWELVELETTER' if n==10 else None); s.cmd('dl',f'10,{n*20},0',f'110,{n*20},0',esc=2)
    s.layer(8,visible=True); s.layer(9,protect=True); s.layer(1); s.keys('iu'); s.esc(1); shot('l_layers'); s.keep('LAYERS')
def text_(s,shot):
    """text of three sizes, three angles, one off the flat plane, and lines with all letters, digits and signs"""
    s.fresh(); s.layer(1)
    for h,w,a,at,t in ((10,8,0,'10,10,0','Small 10 by 8'),(20,15,0,'10,40,0','Normal 20 by 15'),(40,20,0,'10,80,0','Tall 40'),(20,15,45,'300,20,0','At 45'),(20,15,90,'420,20,0','At 90'),(20,15,180,'480,160,0','At 180'),(20,15,0,'10,150,50','Z is 50'),
        (14,9,0,'10,200,0','ABCDEFGHIJKLMNOPQRSTUVWXYZ'),(14,9,0,'10,230,0','abcdefghijklmnopqrstuvwxyz'),(14,9,0,'10,260,0','0123456789 .,:;!?+-=*/()[]<>'),(14,9,0,'10,290,0',"#$%&@_'\"")):
        s.layer(2 if h==14 else 1); s.opts('dts',h=h,w=w,a=a); s.esc(2); s.keys('dtp'); s.xy(at); s.type(t+'\n'); time.sleep(.2); s.esc(2)
    s.opts('dts',h=20,w=15,a=0); s.esc(2); s.keys('iu'); s.esc(1); shot('l_text'); s.keep('TEXT')
def holes(s,shot):
    """Bind, Group, a group in a group, Join, and Explode"""
    s.fresh(); s.layer(1); s.cmd('db','20,20,0','120,100,0',esc=2); s.cmd('db','30,30,0','60,60,0',esc=2); s.cmd('dc','90,60,0','105,60,0',esc=2); s.keys('sob'); s.win('10,10,0','130,110,0'); s.esc(2)
    s.layer(2); s.cmd('db','160,20,0','200,60,0',esc=2); s.cmd('dl','160,70,0','200,70,0',esc=2); s.keys('sog'); s.win('150,10,0','210,80,0'); s.esc(2)
    s.cmd('db','160,90,0','200,110,0',esc=2); s.keys('sog'); s.win('150,10,0','210,120,0'); s.esc(2)
    s.layer(3); s.cmd('dl','240,20,0','300,20,0','300,80,30','240,80,30','240,20,0',esc=2); s.keys('soj'); s.win('230,10,0','310,90,0'); s.esc(2)
    s.layer(4); s.keys('dp'); s.key('6'); time.sleep(.2); s.key('o'); time.sleep(.3); s.xy('360,50,0','390,50,0'); s.esc(2); s.keys('se'); s.win('325,10,0','395,90,0'); s.esc(2)
    s.keys('iu'); s.esc(1); shot('l_holes'); s.keep('HOLES')
def triangles(s,shot):
    """a pyramid of our own read from a Wavefront file, P1.OBJ: one square and four triangles"""
    s.fresh(); s.named('fiw','P1.OBJ'); s.xy('0,0,0'); time.sleep(.5); s.esc(2); s.keys('ia'); s.esc(1); shot('l_tri'); s.keep("TRIANGLE")
def exports(s,shot,names,pictures=()):
    """loads each drawing and writes it as DXF, POV and HPGL; those in pictures as PCX and TGA too"""
    s.esc(2); s.keys('fcp'); time.sleep(.5); s.click(190,93); time.sleep(.5); s.esc(4)      # the click on HP7470 closes the window by itself
    for n in names:
        s.fresh(); s.named('fl',n); s.esc(2)
        for k in('fxd','fxo'): s.named(k,n); time.sleep(.6); s.key('o'); time.sleep(1); s.esc(3)
        s.keys('fco'); s.key('5'); time.sleep(.2); s.type(n+'.PLT\n'); time.sleep(.3); s.key('o'); time.sleep(.3); s.esc(2)
        s.keys('pg'); time.sleep(.6); s.key('o'); time.sleep(1.5); s.key('o'); time.sleep(3); shot('x_'+n); s.key('o'); time.sleep(.6); s.esc(3)
        if n in pictures:
            s.iso()
            for k,b in(('fxt','Return'),('fxc','s')): s.keys(k); s.key(b); time.sleep(.6); s.key('f'); s.type(n+'\n'); s.key('o'); time.sleep(4); s.key('o'); time.sleep(1); s.esc(3)
            s.front()
def settings(s,shot):
    """one line, with every setting we can change set to something else"""
    s.fresh(); s.cmd('dl','10,20,30','110,120,130',esc=2)
    s.keys('fn'); time.sleep(.5); s.key('n'); time.sleep(.6); shot('st_a'); s.key('3'); time.sleep(.2); s.key('f'); s.type('2\n'); time.sleep(.2); shot('st_b'); s.key('c'); time.sleep(.5); s.esc(2); shot('st_c')
    s.opts('og',x=20,y=25,z=30,i=2,j=3,k=4); s.esc(2); s.keys('rl'); time.sleep(.4); shot('st_l'); s.key('x'); s.type('400\n'); s.key('y'); s.type('600\n'); s.key('z'); s.type('-800\n'); time.sleep(.2); shot('st_l2'); s.key('o'); s.esc(2)
    s.key('F6'); s.key('F9'); s.key('F10'); time.sleep(.3)
    for y,v in ((252,60),(270,20),(288,5),(306,30),(324,3)): s.click(605,y); time.sleep(.3); s.type(f'{v}\n'); time.sleep(.3)
    s.keys('iu'); s.esc(1); shot('st_v'); s.keep('SETTINGS'); s.key('F6'); s.key('F9'); s.key('F10')
def plots(s,shot,names):
    """HPGL files only. The plotter must be chosen already"""
    for n in names:
        s.fresh(); s.named('fl',n); s.esc(3); s.keys('fco'); time.sleep(.3); s.key('5'); time.sleep(.3); s.type(n+'.PLT\n'); time.sleep(.4); s.key('o'); time.sleep(.4); s.esc(3)
        s.keys('pg'); time.sleep(.8); s.key('o'); time.sleep(1.5); s.key('o'); time.sleep(3); s.key('o'); time.sleep(.8); s.esc(3)
def wheel(s,shot,hold=False):
    """a practice piece at hand speed: a hand wheel with seven holes, a hub, six pins and a turned knob. Prints the seconds of each step"""
    T=[time.time()]; L=[]
    def step(name,pic=True):
        n=time.time(); L.append((name,round(n-T[0],1))); print(f'{L[-1][1]:6} {name}')
        if pic: shot(f'w{len(L):02}')
        T[0]=time.time()
    s.fresh(); T[0]=time.time()
    s.layer(1,name='Wheel'); step('layer, name')
    s.cmd('dc','200,220,0','320,220,0',esc=2); step('big circle')
    s.cmd('dc','200,220,0','220,220,0',esc=2); step('middle hole')
    s.cmd('dc','270,220,0','295,220,0',esc=2); step('outer hole')
    s.keys('ea'); s.win('262,190,0','300,250,0'); s.key('c'); s.key('t'); s.type('5\n'); time.sleep(.4); shot('wa'); s.key('o'); time.sleep(.5); s.xy('200,220,0','r0,0,0'); time.sleep(.5); s.esc(2); step('array round the centre')
    s.keys('iu'); s.esc(1); s.keys('sob'); s.win('70,90,0','330,350,0'); s.esc(2); step('bind')
    s.keys('sx'); s.win('70,90,0','330,350,0'); time.sleep(.3); s.key('d'); s.type('1\n'); s.key('t'); s.type('0\n'); time.sleep(.3); s.key('o'); time.sleep(.5); s.xy('200,220,0','200,220,25'); time.sleep(1); s.esc(2); step('extrude')
    s.layer(5,name='Hub'); step('layer 2')
    s.opts('3p',w=True,s=24,t=12); s.xy('200,220,-20','234,220,-20','200,220,45'); s.esc(2); step('walled tube')
    s.layer(4,name='Knob'); s.cmd('do','410,20,0','422,20,0','422,50,0','442,70,0','442,90,0','425,105,0','410,108,0',esc=2); step('profile')
    s.keys('sr'); s.win('405,15,0','450,110,0'); time.sleep(.4); s.key('o'); time.sleep(.5); s.xy('410,20,0','410,100,0'); time.sleep(1); s.esc(2); step('revolve')
    s.key('Shift_L+F4'); time.sleep(.6); s.keys('ia'); s.esc(1); step('iso, all')
    if hold: return
    s.facets('u'); step('facets',0); s.render('a'); step('shade'); s.key('Return'); time.sleep(.6); s.esc(2)
    T[0]=time.time(); s.key('Alt_L+F4'); time.sleep(.6); s.keys('ia'); s.esc(1); step('perspective')
    s.keys('fs'); time.sleep(.4); s.key('f'); time.sleep(.2); s.type('WHEEL\n'); time.sleep(.3); s.key('o'); time.sleep(1); s.key('o'); time.sleep(.6); s.esc(2); step('save',0)
    print(len(L),'steps',round(sum(t for _,t in L)),'seconds')
