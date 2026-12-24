"""wagon-film.py [film] [FIRST LAST] - draws the wagon in one go at a person's speed, and with film records the hidden screen as rec/wagon.mkv, with its moments in rec/wagon.json.
Marks that end in ~0 are off camera. Start at the reminder window, before C is pressed. Every step reads the program's screen; a click that went astray shows in the check of the saved drawing."""
import json,os,signal,subprocess,sys,time
import scene; from scene import *      # scene.py is wagon-steps.py
FILM='film' in sys.argv; NAME=os.environ.get('NAME','wagon'); out=D+'/rec/'+NAME; LOG=[]; T0=0; s=None; F=float(os.environ.get('FAST','1'))
def M(n): LOG.append((n,round(time.time()-T0,3)))
def on(n,rest=0): s.home(); s.speed=F; M(n); t(rest)
def off(n,*fs):
    s.home(); M(n+'~0'); s.speed=3
    for f in fs: f(s)
    s.home(); s.speed=F; t(.15)
def P(*pts):
    for p in pts: s.pt(*p); t(.14)
def do(keys): s.keys(keys,.25)
def menu(*a): s.menu(*a)
def grid(s): s.keys('og')
def w_open():
    M('a2'); t(7); M('a2.go'); s.speed=F; s.move(116,372,.8); t(.3); s.key('c'); t(1.6)
    off('xstart',scene.xstart); s.move(320,250)
    on('a3',.4); s.key('d'); M('a3.keys'); t(1.5); s.key('Escape'); t(.5); s.key('e'); t(1.2); s.key('Escape'); t(.4); s.home(); M('a3.side'); s.move(622,SIDE['line'],1.2); t(.4); s.move(622,SIDE['text'],1.6); t(.3); s.move(622,SIDE['boundary'],1.6); t(.3); s.move(330,250,.8); t(.3)
def w_sheet():
    on('b1'); s.menu('File','New'); t(.7); M('b1.units'); s.click(290,138); t(.6); s.key('f'); t(.8); s.key('o'); t(.6); M('b1.scale'); s.key('w'); t(.3); s.type('3\n'); t(.7); s.key('p'); t(.3); s.type('1\n'); t(1.1); M('b1.ok'); s.key('o'); t(.8); s.home(); s.view=FULL
    M('b2'); t(1)
    on('b3'); s.menu('Option','Grid'); t(.4)
    for key,v in(('x',1),('y',1)): s.key(key); t(.2); s.type(f'{v}\n'); t(.25)
    M('b3.snap')
    for key,v in(('h',.25),('v',.25)): s.key(key); t(.2); s.type(f'{v}\n'); t(.25)
    s.key('g'); t(.25); s.key('s'); t(.4); s.key('o'); t(.5); s.home(); M('b3.dots'); t(1.2)
    off('xlayers',scene.xlayers)
    on('b4'); s.click(20,31); t(1.6); s.choose('003',(140,195,330,310),(343,(207,302))); t(.5); s.choose('005',(140,195,330,310),(343,(207,302))); t(.5); M('b4.pick'); s.choose('002',(140,195,330,310),(343,(207,302))); t(.7); s.key('o'); t(.4); s.home(); s.move(100,60,.8); t(.8)
def w_wagon():
    on('c1'); s.hatch('Horiz'); off('xc1',lambda s: kind(s,'l')); on('c1.box'); do('dop'); P((7.5,11.5),(8,8.75),(18,8.75),(18.5,11.5)); M('c1.close'); s.type('c\n'); t(.4); s.key('Escape'); t(.15); s.home(); s.move(200,330,.8); t(.8)
    off('xc2',scene.c3l); on('c2'); do('do'); M('c2.set'); s.key('s'); t(.4); s.key('s'); t(.9); s.key('o'); t(.3); s.home(); M('c2.top'); do('dop'); P((7.5,11.5),(6.25,16),(9.5,15.75),(13,15.5),(16.5,15.75),(19.75,16),(18.5,11.5)); M('c2.fill'); s.key('Escape'); t(.5); s.home(); t(.8)
    M('c3'); s.move(*s.at(7.5,11.2)); t(.4); s.move(*s.at(18.5,11.2),.55); t(.8)
    off('xc4',scene.c4l); on('c4')
    for i,(a,b) in enumerate((('9.5,11.5','9.25,15.5'),('13,11.5','13,15.25'),('16.5,11.5','16.75,15.5'))):
        if i<2: M(('c4.one','c4.type')[i])
        do('dl'); s.xy(a); t(.35); s.xy(b); t(.35); s.home()
    t(.5)
def w_wheels():
    off('xd1',scene.d1l); on('d1'); do('iw'); M('d1.win'); P((11.75,5.25),(20.25,11.25)); s.still(.3); s.home(); s.view=(1.4-11.75*71.19,450+5.25*71.19,71.19); t(.4)
    on('d2'); s.click(622,SIDE['circle']); t(.4); M('d2.mid'); s.pt(16,8.25); t(.5); M('d2.type'); s.type('r2.25,0'); t(.4); s.key('Return'); t(.5); s.home(); t(.6)
    off('xd3',scene.d3l); on('d3'); icon(s,'circle',(16,8.25),(16,8.75)); M('d3.spoke'); icon(s,'line',(16,8.75),(16,10.5)); t(.4)
    on('d4'); do('ea'); corners(s,(15.75,8.5),(16.25,9)); s.key('c'); t(.5); M('d4.num'); s.key('t'); t(.3); s.type('11\n'); t(.8); s.key('o'); t(.4); M('d4.hub'); s.pt(16,8.25); t(1); s.home(); s.move(560,420); t(1)
    on('d5'); out_(); M('d5.copy'); do('ec'); corners(s,(15.25,7.5),(16.75,9)); P((16,8.25),(9.5,7.75)); t(.5); s.home(); M('d5.scale'); do('es'); corners(s,(8.75,7),(10.25,8.5)); t(.2)
    for key in 'xy': s.key(key); t(.2); s.type('.8\n'); t(.3)
    s.key('o'); t(.4); s.pt(9.5,7.75); t(.8); s.home()
    off('xd6',scene.d6l); on('d6'); do('dop'); M('d6.wide'); s.type('.25\n'); t(.4); M('d6.pole'); P((9.5,7.75),(1.25,7)); s.home(); M('d6.back'); do('dop'); s.type('.25\n'); t(.3); P((9.5,7.75),(16,8.25)); s.home(); s.move(300,380,.8); t(.5)
    on('d7',.8); M('d7.up'); do('iu'); s.still(.3); s.home(); t(1)
def out_(): do('ia'); s.still(.3); s.home(); s.view=FULL; t(.4)
def w_ground():
    off('xe1',lambda s: (s.fill(None),scene.e1l(s))); on('e1'); s.fill('SOLID'); M('e1.six'); do('dop'); P((12.25,8.75),(12,9.75),(12.25,10.75),(13.5,10.75),(13.75,9.75),(13.5,8.75)); s.type('c\n'); t(.3); s.key('Escape'); t(.2); s.home(); t(.4)
    off('xe2',scene.e1m); on('e1.hoops'); scene.e1h(s); t(.5)
    off('xf1',scene.f1l); on('f1'); s.hatch('Slash'); M('f1.draw'); do('dop'); P((1,5),(1,5.75),(8,6),(22,6),(29,5.75),(29,5)); s.type('c\n'); t(.3); s.key('Escape'); t(.2); s.home(); t(.5)
    off('xf2',scene.f1m,scene.f1p,scene.f3l)
    on('f2'); zoom(s,(17,5),(23,9)); M('f2.petal'); icon(s,'circle',(20,7.5),(20,7.75)); M('f2.array'); do('ea'); corners(s,(19.5,7.25),(20.5,7.75)); s.key('c'); t(.3); s.key('t'); t(.3); s.type('4\n'); t(.4); s.key('o'); t(.4); s.pt(20,7.25); t(.8); s.home(); M('f2.stem'); icon(s,'line',(20,6),(20,7)); t(.6)
    on('f3'); do('sm'); M('f3.win'); corners(s,(19.25,5.75),(20.75,8)); M('f3.name'); s.type('FLOWER\n'); t(.5); M('f3.base'); s.pt(20,6); t(.7); s.home()
    on('f4'); out_(); use(s,21.25,6,.7); M('f4.more')
    for x,y,k in((12.75,6,.5),(4,5.75,.5),(25,6,.7)): use(s,x,y,k)
    t(.4)
    off('xf5',scene.f2l); on('f5'); do('dop'); P((28.5,6.5),(29,5.75),(29,6.75),(29.25,5.75),(29.5,6.5)); s.home(); M('f5.array'); do('ea'); corners(s,(28.25,6.25),(28.75,6.75)); M('f5.path'); s.key('p'); t(.4); s.key('t'); t(.3); s.type('22\n'); t(.5); s.key('o'); t(.4); M('f5.top'); corners(s,(.75,5.5),(1.25,6)); s.pt(29,5.75); t(1.4); s.home(); t(.8)
def w_behind():
    off('xg1',scene.g1l); on('g1'); do('dop'); P((23.25,8.75),(26.75,8.75),(27,11.5),(23,11.5)); s.type('c\n'); t(.3); s.key('Escape'); t(.2); s.home()
    off('xg2',scene.g1a); on('g1.arch'); scene.g1c(s); t(.6)
    off('xg3',lambda s:(s.layer(4),s.fill('SOLID'),s.keys('dcseo',.25))); on('g1b'); scene.g1e(s); M('g1b.gray'); s.move(*s.at(27,18),.8); t(1.5)
    off('xg4',lambda s:(s.key('Shift_L+F1'),t(1),s.home(),s.fill('BW75%'))); on('g1b.dots'); scene.g1e(s); s.move(*s.at(27,18),.8); t(1)
    off('xg5',scene.g1r); on('g2'); icon(s,'box',(22.25,6),(22.5,10.5)); M('g2.copy'); do('ec'); corners(s,(22,5.75),(22.25,6.25)); P((22.25,6),(27.5,6)); t(.5); s.home(); t(.4)
def w_sizes():
    off('xh1',scene.g2l,scene.h1l); on('h1'); do('mdp'); P((7.5,4),(18.5,4)); M('h1.read'); t(.3); s.key('Escape'); t(.15); s.home(); s.move(320,430,.8); t(2)
    on('h2'); do('mdp'); P((22.25,4),(27.75,4)); s.home(); M('h2.up'); icon(s,'dimension',(29.25,6),(29.25,16.5)); t(.8)
    on('h3'); scene.h3(s); t(.5)
    off('xh4',scene.h3t,scene.h4l); on('h4'); scene.h4(s); t(1)
def w_save():
    off('xi1',scene.i1,lambda s:s.fill(None)); on('i1'); do('og'); t(.4); s.key('g'); t(.4); s.key('s'); t(.4); s.key('o'); t(.4); s.home(); M('i1.clean'); update(s); t(.3); M('i1.save'); scene.i1s(s); t(.4)
    M('i1.new'); s.move(300,300,.5); s.click(38,6); t(.3)
    w=[q for q in words(None,(0,20,640,300)) if q[0].startswith(('New','Load'))]
    for a,x,y in w[:2]: s.move(x+14,y+8); t(.9)
    s.key('Escape'); t(.2); s.move(320,430,.8); s.home(); t(.3)
    on('i2'); s.menu('Option','Style'); t(1.2); M('i2.thick'); s.key('t'); t(2.2); s.key('Escape'); t(.4); s.home(); s.move(4,447,.7); t(1)
SCENES=[w_open,w_sheet,w_wagon,w_wheels,w_ground,w_behind,w_sizes,w_save]
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x.startswith('w_')]; go=SCENES[[f.__name__ for f in SCENES].index(a[0]):] if a else SCENES
    if len(a)>1: go=go[:[f.__name__ for f in go].index(a[1])+1]
    awake(1); s=Studio(speed=F); s.view=FULL; ok=False; R=None; T0=time.time()
    try:
        if FILM:
            os.makedirs(D+'/rec',exist_ok=True); log=open(out+'.log','w'); R=subprocess.Popen(['ffmpeg','-y','-loglevel','info','-thread_queue_size','1024','-f','x11grab','-framerate','30','-video_size','1280x960','-draw_mouse','0','-i',':161','-c:v','libx264','-preset','ultrafast','-threads','4','-crf','4','-pix_fmt','yuv444p',out+'.mkv'],stdin=subprocess.DEVNULL,stderr=log)
            q=time.time()
            while time.time()-q<10 and 'Output #0' not in open(out+'.log').read(): time.sleep(.02)
            T0=time.time(); time.sleep(.5)
        for f in go: f(); print(f.__name__,round(time.time()-T0,1),flush=True)
        M('end'); time.sleep(.8); ok=True
    except BaseException as e: print('PROBLEM',repr(e),LOG[-1:],flush=True); grab().save(D+'/shots/problem.png')
    finally:
        if R: R.send_signal(signal.SIGINT); R.wait()
        s.close()
        if ok: json.dump(dict(ok=ok,marks=LOG,notes=[]),open(out+'.json','w'))
        grab().save(D+'/shots/film-end.png'); awake(0); print('ok' if ok else 'failed')
