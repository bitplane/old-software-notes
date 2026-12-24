# the whole film in one run: starts at the task menu, with an empty project Glass. Marks stand where a step begins; what lies between ( and ) is cut out
import subprocess,signal,json,types
FILM=globals().get('FILM',True); marks=[]; T0=[0]; rec=[None]; cur=['']
def mark(n):
    t=time.time()-T0[0]; marks.append((n,round(t,3))); print(f'@ {t:.2f} {n}',flush=True)
    if n not in '()': cur[0]=n
def record(n):
    marks.clear(); os.makedirs(D+'/rec',exist_ok=True)
    if FILM:
        log=open(f'{D}/rec/{n}.log','w'); rec[0]=subprocess.Popen(['ffmpeg','-y','-thread_queue_size','512','-f','x11grab','-draw_mouse','0','-framerate','30','-video_size','1024x768','-i',':181','-c:v','libx264','-preset','ultrafast','-threads','6','-crf','4','-pix_fmt','yuv444p',f'{D}/rec/{n}.mkv'],stdin=subprocess.DEVNULL,stderr=log); t=time.time()
        while time.time()-t<10 and 'Output #0' not in open(f'{D}/rec/{n}.log').read(): time.sleep(.02)
    T0[0]=time.time()
def end(n):
    mark('end')
    if rec[0]: time.sleep(.5); rec[0].send_signal(signal.SIGINT); rec[0].wait(); rec[0]=None
    json.dump(marks,open(f'{D}/rec/{n}.json','w'))
def aim(what,then=None,**k):
    """moves the bar to a line of a menu; then: what to do in place of the click"""
    def p(b=1): del s.press; then() if then else None
    s.press=p
    try: s.pick(what,**k)
    finally: s.__dict__.pop('press',None)
def hide(): mark('('); s.press()
def quiet_refresh(): mark('('); refresh(); s.move(700,420); mark(')')
def box_group(b,to,n,angle,d2,place=None):
    """Group, One area, copies turned round 0,0; d2 and place: names of the marks for the window and for the place"""
    p,q=(v.replace(',','\\') for v in b.split()); s.cmd('group'); time.sleep(.6); s.pick('One area'); time.sleep(.4); area(p,q)
    s.pick('No mod'); time.sleep(.6)
    if d2: mark(d2)
    s.at('0\\0'); s.until('MANIPULATIONS'); s.calm(); mark(cur[0]+'t'); s.click(305,408); time.sleep(.5); s.click(305,434); time.sleep(.5); mark(cur[0]+'n'); s.click(538,434); time.sleep(.5)
    if n=='11': s.pick('Other'); time.sleep(.5); s.type('11\n'); time.sleep(.4)
    else: s.pick(n); time.sleep(.3)
    s.click(305,459); time.sleep(.5); s.click(520,459); time.sleep(.5); s.pick(angle,scroll=True); time.sleep(.5); s.key('Return'); time.sleep(.4); s.click(346,483); time.sleep(.5); m=s.menu(); shot('grp'+cur[0]); s.ok(); time.sleep(.8)
    if place: mark(place); time.sleep(1); mark(place+'.1')
    s.at('0.001\\0'); mark(to); close(); settle()
def fill_(x,y,width,dist,names=()):
    n=list(names)+[None]*9; s.back('Cross','Closed'); n[0] and mark(n[0]); s.on_item(x,y); s.press() if 'indicated' in s.say() else print('NOT ASKED',s.say()); time.sleep(.3); s.until('HATCHING PARAMETERS'); s.calm()
    for f,v,m in (('Angle','0',None),('Line width',width,n[1]),('Distance',dist,n[2])):
        if m: mark(m)
        s.field(f); time.sleep(.4); s.pick(v,nth=-1 if f!='Angle' else 0,scroll=True); time.sleep(.3)
    s.ok(); n[3] and mark(n[3]); time.sleep(.4)
at0=s.at; AT=[False]
def at_(*p):
    if AT[0]: AT[0]+=1; mark(f'{AT[1]}.{AT[0]-1}')
    at0(*p)
s.at=at_
def sized(name,*a,**k): mark(name); AT[:]=[1,name]; size('Linear',*a,**k); AT[:]=[False]; mark(name+'.r'); s.press(3); time.sleep(.5)

def s1():
    print(s.menu()[:3]); s.leave(('DESI-III TASKS',)); time.sleep(.5); record('s1'); time.sleep(1)
    mark('b1'); time.sleep(.3); aim('Edit drawing',hide); s.until('DRAWING PROJECTS'); s.pick('Glass',nth=-1,scroll=True); time.sleep(.8); s.calm(); assert 'DRAWING PROJECTS' not in s.menu(); mark(')'); time.sleep(.4)
    s.press(); s.until('DRAWINGS'); s.pick('New'); time.sleep(.5); s.type('Round window\n'); time.sleep(.6); s.calm(); s.ok(); t=time.time()
    while 'POSITION' not in s.say() and time.time()-t<20: time.sleep(.2)
    settle(); shot('b1'); mark('b1.1'); s.move(60,37); time.sleep(.6); s.move(s.top('format')+12,37); time.sleep(1)
    mark('a3'); s.move(943,110); s.go(0,520,.35,0); time.sleep(.3); mark('a3.1'); s.move(990,630); s.go(0,-510,.35,0); time.sleep(.3); mark('a3.2'); s.move(260,690); time.sleep(1); shot('a3')
    mark('b2'); dlg('unit','MEASURING UNIT',('Base','Inches'))
    mark('b3'); s.window(s.top('scale'),37,'DRAWING SCALE'); s.calm(); s.field('Scale f'); time.sleep(.6); bar(562,495); mark('b3.1'); s.click(476,433); time.sleep(.5); shot('b3'); s.ok(); s.until('REFERENCE'); s.at(r'39\41'); mark('b3.2'); time.sleep(1); settle()
    mark('b4'); s.cmd('line'); time.sleep(.4); s.at(r'45\0',r'60\10'); time.sleep(1); mark('b4.1'); s.move(943,208); time.sleep(.8); mark('b4.2'); s.press(); time.sleep(.5); print('long ortho',s.on('ortholong')); s.at(r'45\0',r'60\10'); time.sleep(1); shot('b4'); mark('b4.3'); s.aid('undo'); time.sleep(.9); s.press(); time.sleep(1); shot('b4u')
    mark('c1'); s.pen(10,None)
    mark('c2'); curve('10'); mark('c2.1'); q=RED.split(); path(' '.join(q[:4])); mark('c2b'); path(' '.join(q[4:8])); mark('c3'); path(q[8]); time.sleep(.8); mark('c3.1'); path(YEL); time.sleep(.5); off(); quiet_refresh(); shot('c3')
    mark('c4'); fill_(0,30,'2:','Full',('c4.1','c4.2','c4.3','c4.4')); settle(1); mark('c5'); fill_(0,16.4,'4:','Full'); settle(1); off(); quiet_refresh(); shot('c5'); end('s1')
def s2():
    record('s2'); time.sleep(.5)
    mark('d1'); box_group('-1,12 1,29','d4','7','45','d2','d3'); quiet_refresh(); shot('d4')
    mark('d5'); ring(3.8,'10.4','25.2'); off(); mark('d5.1'); fill_(14.2,25.2,'7:','0.5',(None,None,'d5.2')); settle(1); off()
    mark('d5b'); box_group('10,28 11,30','d5b.1','7','45',None); quiet_refresh(); shot('d5')
    mark('d6'); ring(7.5); off(); fill_(7.5,0,'7:','0.5'); settle(1); off(); quiet_refresh(); shot('d6')
    mark('e1'); curve('0'); mark('e1.1'); path(GRN); mark('e2'); path(AMB); off(); mark('e2.1'); fill_(0,35,'5:','0.5'); settle(1); mark('e2.2'); fill_(9,33.8,'3:','Full'); settle(1); off(); quiet_refresh(); shot('e2')
    mark('e3'); box_group('-3,33 9,36','e3.9','11','30',None); quiet_refresh(); shot('e3')
    mark('e4'); ring(36); ring(8.3); off(); mark('e5'); refresh(); time.sleep(.6); shot('e5'); end('s2')
def s3():
    record('s3'); time.sleep(.5)
    mark('f1'); s.window(s.top('layer'),37,'LAYER STATUS'); time.sleep(.6); mark('f1.1'); s.pick('2.',scroll=True); s.until('New name'); s.pick('New name'); time.sleep(.6); s.type('SIZES\n'); time.sleep(1); shot('f1n'); print('NAMES',s.menu())
    s.pick('2.',scroll=True); s.until('New name'); s.pick('Active'); time.sleep(.8); shot('f1a'); print('NAMES',s.menu()); close()
    mark('f2'); s.move(700,420); mark('f2.1'); s.cmd('group'); time.sleep(.6); s.pick('One item'); time.sleep(.5); s.on_item(0,30); time.sleep(.6); print('item:',s.say()); s.press(); time.sleep(.9); s.until('MANIPULATIONS'); s.calm()
    mark('f2.2'); s.click(305,408); time.sleep(.4); s.click(305,434); time.sleep(.4); s.click(538,434); time.sleep(.5); s.pick('1'); time.sleep(.4); shot('one'); s.ok(); time.sleep(.6); print('asks:',s.say()); s.at(r'58\14'); mark('f2.3'); time.sleep(1); close(); settle(); s.move(700,560); shot('f2')
    mark('f2b'); s.aid('zoom'); time.sleep(.6); s.pick('Window'); time.sleep(.5); area('43\\-2','73\\20'); settle(); time.sleep(.5); shot('f2b')
    sized('f3',r'58\14',r'51\5.5',r'65\5.5',r'58\16',level='+1'); shot('f3')
    sized('f4',r'65\1',r'65\1',r'65\14',r'67\7',level='-1'); shot('f4')
    mark('f5'); off(); s.aid('zoom'); time.sleep(.6); s.pick('Drawing lim'); settle(); sized('f5s',r'0\-36',r'-36\0',r'36\0',r'0\-38',level='-1'); off(); quiet_refresh(); shot('f5'); end('s3')
def s4():
    settle(); view(); record('s4'); time.sleep(.5)
    mark('g1b'); style('7:','Roman'); mark('g1'); s.cmd('text'); time.sleep(.6); s.at(r'42\31'); s.until('RELATIVE'); time.sleep(.5); shot('g1'); mark('g1.1'); time.sleep(1); X,Y=s.px(42,31); mark('g1.2'); s.click(X+26,Y-26); time.sleep(.6); s.type('ROUND WINDOW\n'); time.sleep(.8)
    mark('g2'); style('6:'); s.cmd('text'); time.sleep(.6)
    for i,q in enumerate(('1 MIDDLE, BLUE','8 ROUNDS, BLUE','8 PETALS, RED','8 DROPS, YELLOW','12 BORDER, GREEN','12 BORDER, AMBER')): mark(f'g2.{i}'); s.write(42,-8-5*i,q)
    off(); quiet_refresh(); shot('g2')
    mark('g3'); s.layer(1,'Active'); s.layer(2,'Invisible'); refresh(); time.sleep(.6); shot('g3a'); mark('g3.1'); s.layer(2,'Detectable'); shot('g3n'); refresh(); time.sleep(.6); shot('g3b')
    view(); mark('h1'); s.aid('zoom'); time.sleep(.6); s.pick('Window'); time.sleep(.5); area('-4\\22','18\\37'); settle(); mark('h1.1'); time.sleep(.6); shot('h1'); mark('h2'); s.aid('zoom'); time.sleep(.6); s.pick('Drawing lim'); settle(); s.move(700,420); time.sleep(.6); mark('done'); time.sleep(1); shot('final'); 
    mark('k1'); s.move(990,700); time.sleep(.8); mark('k1.1'); s.cmd('tasks'); time.sleep(1.5); mark('k1b'); aim('Plot/print'); time.sleep(1.5)
    mark('k2'); s.pick('Export'); time.sleep(.3); s.pick('DESI-III binary'); s.until('File'); s.calm(); mark('k2.1'); s.press(); time.sleep(.4); s.type('ROUND.DIN\n'); s.calm(); shot('k2a'); hide(); s.until('DRAWING PROJECTS'); s.pick('Glass',nth=-1,scroll=True); s.until('DRAWINGS'); assert 'DRAWING PROJECTS' not in s.menu(); mark(')'); time.sleep(.4); s.pick('Round window',scroll=True); s.calm(); shot('k2b')
    for i in range(4):
        s.press()
        try: s.until('Skip',4); break
        except Problem: s.calm()
    time.sleep(.3); shot('k2c'); s.press_on('All'); time.sleep(1); s.gone('Skip',400); s.calm(); shot('k2d'); mark('k2.2'); time.sleep(.5); end('s4'); s.leave(('EXPORT','DESI-III TASKS'))
try:
    for f in (s1,s2,s3,s4): print('== part',f.__name__,flush=True); f()
finally:
    if rec[0]: rec[0].send_signal(signal.SIGINT); rec[0].wait()
