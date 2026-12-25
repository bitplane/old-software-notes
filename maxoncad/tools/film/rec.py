"""rec.py [-t] [-s SPEED] [FROM [TO]] - on the emulator machine: does the film's steps in MaxonCAD in one go and records each line as rec/ID.mkv (the program's screen, 1280x1024, 30 a second), with the times of its marks in rec/ID.json.
-t: without recording. -reset: puts the print window back to its first settings before that. CUT and GO enclose what is left out of the film. Each line's last picture goes to shots/f-ID.png."""
import json,math,os,signal,subprocess,sys,time
L,F=[os.path.expanduser('~/tmp/maxoncad-'+n) for n in ('learn','film')]; os.chdir(L); sys.path.insert(0,L)
from amiga import *
from icad import *
import builtins; builtins.shot=lambda *a,**k: None
import ring
from ring import d,field,pen,zoom,full,wide,grid,clear,lines,poly,polar,pick,on,circle,C,A,B1,B2,GB,MOT
T=lambda x,y:('t',x,y)
ORDER='a3 b1 b2 b3 b4 c1 c2 c3 c4 c5 d1 d2 d3 d4 d5 e1 e2 e3 e4 f1 f2 f3 f4 g1 a1 a2'.split()
class Rec(Icad):
    ff=None; marks=[]; t0=0
    def start(s,k):
        out=f'{F}/rec/{k}'; s.marks=[]; s.t0=time.time()
        if TRIAL: return
        log=open(out+'.log','w'); s.ff=subprocess.Popen(['ffmpeg','-y','-hide_banner','-loglevel','info','-thread_queue_size','1024','-f','x11grab','-draw_mouse','0','-framerate','30','-video_size','1280x1024','-i',f':521+{W[0]+2*OX},{W[1]+2*OY}','-c:v','libx264rgb','-preset','ultrafast','-crf','0','-g','30',out+'.mkv'],stdout=log,stderr=log,stdin=subprocess.DEVNULL)
        t=time.time()
        while time.time()-t<15 and 'Output #0' not in open(out+'.log').read(): time.sleep(.03)
        s.t0=float(open(out+'.log').read().split('start: ')[1].split(',')[0]); time.sleep(.6)
    def mk(s,n): s.marks.append((n,round(time.time()-s.t0,3)))
    def stop(s,k):
        s.mk('end'); time.sleep(.6)
        if s.ff: s.ff.send_signal(signal.SIGINT); s.ff.wait(); s.ff=None
        json.dump(s.marks,open(f'{F}/rec/{k}.json','w')); grab().crop((OX,OY,OX+640,OY+512)).save(f'{L}/shots/f-{k}.png')
    def slow(s,x,y,sec):
        "the pointer to a place on the sheet, in a straight line, in so many seconds"
        X,Y=s.at(x,y); s.slowpx(X,Y,sec)
    def slowpx(s,X,Y,sec):
        x0,y0=s.x,s.y; n=max(2,int(sec/.03)); t=time.time()
        for i in range(1,n+1):
            s.step(x0+(X-x0)*i/n,y0+(Y-y0)*i/n); w=t+sec*i/n-time.time()
            if w>0: time.sleep(w)
        s.x,s.y=X,Y
    def po(s,x,y,rest=.5): s.goto(*s.at(x,y)); time.sleep(rest)
    def hold(s,top,items,out=(300,480)):
        "opens a menu, goes slowly to some of its lines, and leaves it without choosing"
        bar={'Zeichnung':20,'Zeichnen':245,'Bearbeiten':407}[top]; s.goto(bar,4); s.down(3); time.sleep(.6); s.mk('open-'+top)
        for t in items:
            q=s.find(t); s.move(bar+20,s.y,1,0); s.move(bar+20,q[1],.7,0); s.mk(t); time.sleep(1.0)
        s.move(*out,1,0); time.sleep(.15); s.up(3); time.sleep(.3)
    # ---- the lines
    def a3(s):
        s.goto(300,300); s.mk('empty'); time.sleep(1.2); s.goto(110,30); s.hold('Zeichnen',['Rechteck','Text']); s.mk('file'); s.hold('Zeichnung',['Zeichnung ausgeben','Zeichnung speichern']); time.sleep(.6)
    def b1(s):
        s.mk('go'); h.type('-'); time.sleep(.6); s.look(); pen(1,2,1); s.mk('k1'); d('k1',T(*C)); s.mk('r'); field(82.5); time.sleep(.3); s.mk('c80'); circle(C,40); s.mk('c95'); circle(C,47.5); time.sleep(.4)
    def b2(s): s.mk('pen'); pen(1,1,5); circle(C,57.5); s.mk('c130'); circle(C,65); s.mk('lines'); d('l1',(100,-12),(100,-188)); d('',(12,-100),(188,-100)); time.sleep(.3)
    def b3(s):
        s.mk('zoom'); zoom(76,-24,136,-72); s.mk('green'); pen(2,2,1); d('k1',(100,-42.5)); field(3.4); pen(None,1); d('b3',(100,-46.5)); d('',(96,-42.5),T(102.83,-39.67)); s.mk('CUT')
        d('sm',(95,-37),(105,-48)); s.menu('Bearbeiten','Gruppe','Gruppieren'); time.sleep(.4); clear(); s.mk('GO')
        s.mk('yellow'); pen(4,2); d('k1',(100,-35)); field(4.5); s.mk('wide'); d('k1',(100,-35)); field(7.5); time.sleep(.3); s.mk('done'); s.mk('CUT')
        pen(1,1,5); d('l1',(100,-26),(100,-44)); d('sm',(90,-25),(110,-45)); s.menu('Bearbeiten','Gruppe','Gruppieren'); time.sleep(.4); clear(); time.sleep(.3); s.mk('GO'); time.sleep(.2)
    MH=90
    def measure(s):
        "from center to center, both picked on their circles"
        d('ms'); d('pz'); s.click(*s.at(100-3.4,-42.5)); time.sleep(.3); d('pz'); u=polar(65,s.MH); w=math.radians(20); s.click(*s.at(u[0]+7.5*math.cos(w),u[1]+7.5*math.sin(w))); time.sleep(.5); s.mk('value'); w=s.status(); print('measured',w,flush=True); want={90:'T:7.5',75:'T:17.6',70:'T:22.5'}[s.MH]
        if want+' ' not in w: raise Problem('measured '+w)
    def turn(s,a,rest=0):
        s.menu('Bearbeiten','Element ändern','Drehen',shot=lambda:(s.mk('drehen'),time.sleep(rest))); time.sleep(.3); s.mk('pick'); u=polar(65,s.MH); w=math.radians(s.MH+45)
        grid(False); s.click(*s.at(u[0]+7.5*math.cos(w),u[1]+7.5*math.sin(w))); time.sleep(.4); s.mk('mid'); grid(True); s.pt(*C); field(0); s.mk('angle'); field(-a); s.mk('turned'); s.MH-=a; time.sleep(.5)
    def b4(s): s.mk('point'); s.po(100,-38.5,.8); s.mk('ms'); s.measure(); time.sleep(1)
    def c1(s): s.mk('still'); time.sleep(3)
    def c2(s): s.mk('go'); s.po(100,-52,.3); s.mk('menu'); s.turn(15,1.5); s.po(108,-52,.5)
    def c3(s): s.mk('ms'); s.measure(); time.sleep(1.5)
    def c4(s): s.mk('go'); s.turn(5); s.mk('ms'); s.measure(); time.sleep(1.5)
    def c5(s):
        s.mk('go'); wide(); time.sleep(.3); s.mk('box'); d('sm',(94,-24),(133,-49)); s.mk('copy'); d('md',T(*C)); time.sleep(.3)
        for n in (0,90,3): field(n); time.sleep(.4)
        time.sleep(.6); s.mk('eight'); clear(); time.sleep(.4)
    def d1(s):
        s.mk('draw'); pen(1,3,1); u,v=polar(84,250),polar(91,250); lines([((100,-5),(100,-14))]); d('',T(round(u[0],1),round(u[1],1)),T(round(v[0],1),round(v[1],1))); time.sleep(.3)
        s.mk('trace'); s.po(100,-14,.4); s.slow(100,-100,1.4); s.mk('down'); time.sleep(.3); s.slow(*polar(82,250),1.4); s.mk('marks'); s.slow(*polar(91,250),.5); time.sleep(.6)
    def d2(s):
        s.mk('zoom'); wide(); zoom(196,-12,270,-66); s.mk('poly'); pen(1,2,1); poly(A); s.mk('closed'); time.sleep(.3); s.mk('left'); s.po(212,-30,.7); s.mk('right'); s.po(256,-30,.7)
        s.mk('thread'); lines([((225,-39),(225,-46)),((236,-38.5),(236,-46.5))]); pen(2,1); d('',(225,-38.5),(236,-38.5)); d('',(225,-46.5),(236,-46.5)); s.mk('axis'); pen(1,1,5); d('',(218,-42.5),(249,-42.5)); time.sleep(.3)
    def d3(s):
        s.mk('zoom'); wide(); zoom(196,-134,270,-188); s.mk('one'); pen(1,2,1); poly(B1); s.mk('two'); poly(B2); s.mk('lines')
        lines([((225,-157.5),(225,-172.5)),((234,-160.5),(234,-169.5)),((245,-160.5),(245,-169.5))]); pen(1,1,5); d('',(218,-165),(249,-165)); time.sleep(.2); s.mk('head'); s.po(233,-165,.4); s.slow(226,-165,1.0); time.sleep(.6)
    def d4(s):
        s.mk('edges'); wide(); pen(1,2,1); lines([(T(222,-60),T(222,-140)),(T(241,-60),T(241,-140)),(T(245,-45),T(245,-155))]); pen(1,1,5); d('',T(218,-100),T(250,-100)); s.mk('zoom'); zoom(196,-12,270,-66)
        s.mk('rim'); s.po(223.5,-50,.4); s.slow(223.5,-59,.9); time.sleep(.5); s.mk('pocket'); s.po(243,-47,.4); s.slow(243,-59,.9); time.sleep(.5)
    def d5(s):
        s.mk('go'); pen(1,1,1); grid(False)
        for i,(e,q) in enumerate((((235,-17.5),(235,-28)),((235,-182.5),(235,-178)),((230,-140),(238,-150)))):
            if i==1: s.mk('rest'); wide()
            d('sb',e); s.mk(f'in{i}'); d('ss',q); time.sleep(.6); clear()
        grid(True); s.mk('all'); h.type('x'); time.sleep(.9)
    def dim(s,t,a,b,at):
        s.goto(470,440) if (s.y or 0)<95 or (s.x or 0)>520 else None
        ring.cmd('bv'); time.sleep(.3); d('',a,b)
        if t is not None and t!=s.T: s.mk('field'); field(t); s.T=t
        d('',at); time.sleep(.2)
    T=None
    def e1(s):
        # the 3 is placed 2.5 from the end of the 20: closer than 1.6, the click is pulled onto that end and the number comes out upright, 35
        s.mk('zoom'); wide(); zoom(205,-1,265,-80); pen(1,1,1); s.mk('CUT'); s.goto(470,440); h.type('bv'); time.sleep(.5); field('#'); s.T='#'; s.goto(300,440); s.mk('GO')
        s.mk('twenty'); s.dim(None,(225,-17.5),(245,-17.5),(235,-10)); s.mk('three'); s.dim(None,(222,-52.5),(225,-17.5),(222.5,-10)); s.mk('four'); s.dim(None,(245,-72),(241,-72),(243,-80)); time.sleep(.4)
    def e2(s):
        s.mk('zoom'); wide(); zoom(195,-55,275,-150); s.mk('one'); s.dim('ø# j6',T(222,-52.5),T(222,-147.5),(206,-90)); time.sleep(.3)
        s.mk('two'); s.dim('ø# H7',T(245,-45),T(245,-155),(258,-90)); time.sleep(.3); s.mk('rest'); s.dim('ø#',T(222,-60),T(222,-140),(216,-90)); s.dim('ø#',T(245,-17.5),T(245,-182.5),(268,-90)); time.sleep(.4)
    def e3(s):
        s.mk('zoom'); wide(); zoom(80,-20,150,-75); grid(False); pen(1,1,5); s.mk('line'); d('l1','pz'); pick(*on(GB,3.4,60)); d('','pz'); pick(*on(MOT,7.5,300))
        s.mk('CUT'); pen(1,1,1); s.goto(470,440); ring.cmd('bp'); time.sleep(.3); field('#'); s.T='#'; s.goto(470,440); s.mk('GO')
        s.mk('edge'); 
        for c in ((107.5,-41.29),on(GB,4,45)),((107.5,-41.29),on(MOT,7.5,225)): d('','ps'); pick(*c[0]); pick(*c[1])
        d('',(108,-29)); time.sleep(.4); s.mk('eleven'); print('wall',s.status(),flush=True); time.sleep(1.2)
    def e4(s):
        s.mk('zoom'); wide(); zoom(60,-30,140,-104); s.mk('angle'); ring.cmd('bw'); time.sleep(.3); d('',T(100,-100)); d('','pz'); pick(*on(GB,3.4,120)); d('','pz'); pick(*on(MOT,7.5,300)); d('',(105,-72)); time.sleep(.4); s.mk('twenty'); grid(True); s.po(104,-62,1)
    def f1(s):
        s.mk('zoom'); wide(); zoom(196,-134,270,-188); s.mk('motor'); s.po(262,-160,.5); s.slow(248,-160,1.2); time.sleep(.5); s.mk('side'); s.po(204,-165,.5); s.slow(222,-165,1.0); s.mk('in'); s.slow(243,-165,1.6); time.sleep(.6)
    def f2(s):
        s.mk('zoom'); wide(); zoom(196,-12,270,-66); s.mk('up'); s.po(248,-30,.4); s.slow(228,-30,1.4); time.sleep(.5); s.mk('other'); s.po(204,-42.5,.5); s.slow(222,-42.5,1.0); s.mk('in'); s.slow(234,-42.5,1.4); time.sleep(.6)
    def f3(s):
        s.mk('wide'); full(); time.sleep(.3); s.mk('around'); s.po(*polar(72,90),.4)
        for a in range(89,69,-1): s.slow(*polar(72,a),.07)
        time.sleep(.3)
        for a in range(70,91): s.slow(*polar(72,a),.05)
        for a in range(89,69,-1): s.slow(*polar(72,a),.07)
        s.mk('shaft'); s.po(252,-104,.4); s.slow(236,-104,1.3); time.sleep(.4); s.slow(241,-104,.5); time.sleep(.8)
    def f4(s):
        s.mk('point'); wide(); grid(True); s.goto(470,440); s.type('pf'); time.sleep(.3); d('',(102,-161),(125,-182)); d('',(36,-70.5),(24,-17)); s.mk('CUT'); ring.size(); s.menu('Zeichnen','Text','Linksbündig'); time.sleep(.3); s.mk('GO')
        s.mk('deep'); ring.text((127,-184.5),'4 x M8, 11 deep','on ø115'); s.mk('CUT'); time.sleep(.3); s.mk('GO'); s.mk('wide'); ring.text((9,-9.5),'4 x ø9, ø15 x 9','on ø130'); s.mk('CUT'); ring.f3(); ring.f4(); s.goto(500,470); time.sleep(.4); s.mk('GO'); time.sleep(1.2)
    def press(s,x,y):
        "a button that stays blue when it's chosen"
        import numpy as np
        for _ in range(4):
            s.click(x,y); time.sleep(.5); a=np.asarray(grab().crop((OX,OY,OX+640,OY+512)))[y-7:y+7,x-8:x+9].reshape(-1,3).astype(int)
            if (abs(a-[0x66,0x77,0x99]).sum(1)<60).mean()>.3: return
            print('button',x,y,'not set - again',flush=True)
        raise Problem(f'button {x},{y}')
    def g1(s):
        s.mk('go'); s.menu('Zeichnung','Zeichnung ausgeben','Drucker')
        for _ in range(40):
            time.sleep(.25)
            if s.find('Drucken',exact=True) and s.find('mittiger Ausschnitt'): break
        time.sleep(.6); s.mk('dense'); s.press(323,136); s.mk('turn'); s.press(357,226); time.sleep(.3); s.mk('max'); s.click(504,74); time.sleep(1); w=[p[0] for p in s.words((90,20,540,420))]; print(w,flush=True)
        if not any('19.68' in x for x in w): raise Problem('paper size')
        s.mk('print'); s.click(144,402); s.mk('CUT')
        f=L+'/serial.out'; n0=os.path.getsize(f); print('serial from',n0,flush=True); t=time.time(); n=same=0
        while time.time()-t<240 and not TRIAL:
            time.sleep(3); k=os.path.getsize(f); same=same+1 if k==n else 0; n=k
            if same>4: break
        print('printed',n-n0,round(time.time()-t),flush=True); s.goto(500,470); time.sleep(.6); s.mk('GO'); time.sleep(.5)
    def a1(s): s.look(); s.po(270,-120,.1); s.mk('ring'); time.sleep(5); s.mk('go'); s.po(150,-60,.1); time.sleep(.5)
    def a2(s):
        s.mk('ring'); s.po(100,-100,.3)
        for a in range(90,-275,-12): s.slow(*polar(65,a),.06)
        s.mk('green'); s.po(100,-47,.6); s.mk('yellow'); s.po(122.2,-47,.8); s.mk('between'); s.po(111,-47,.5); s.slow(107,-46,.6); s.slow(115,-46,.8); s.slow(111,-47,.5); time.sleep(1)
if __name__=='__main__':
    a=sys.argv[1:]; TRIAL='-t' in a; sp=float(a[a.index('-s')+1]) if '-s' in a else 2.0; ids=[x for x in a if x in ORDER]; i,j=(ORDER.index(ids[0]) if ids else 0),(ORDER.index(ids[-1]) if ids else len(ORDER)-1)
    for q in ('rec','sheets'): os.makedirs(f'{F}/{q}',exist_ok=True)
    awake(1); h=Rec(speed=sp); ring.setup(h); k='begin'
    try:
        if i==0: h.goto(300,300); h.restart(); time.sleep(1); ring.ready(); h.look()
        else:
            h.look()
            if ids[0]=='c5': h.type('l1'); time.sleep(.3); wide(); zoom(76,-24,136,-72); d('ms'); h.goto(*h.at(130,-36)); time.sleep(.5)
            h.MH=90 if i<=ORDER.index('c2') else 75 if i<=ORDER.index('c4') else 70
        if '-reset' in a:      # the print window keeps its last settings: back to what it shows after a fresh start
            h.menu('Zeichnung','Zeichnung ausgeben','Drucker'); time.sleep(2.5); h.click(*h.find('Preferences')); time.sleep(.8); h.press(*[q+d for q,d in zip(h.find('normale Lage'),(0,0))]); h.press(210,136); grab().crop((OX,OY,OX+640,OY+512)).save(L+'/shots/reset.png'); h.click(*h.find('Abbruch',exact=True)); time.sleep(1)
            h.menu('Zeichnung','Zeichnung ausgeben','Drucker'); time.sleep(2.5); grab().crop((OX,OY,OX+640,OY+512)).save(L+'/shots/reset2.png'); h.click(*h.find('Abbruch',exact=True)); time.sleep(1); h.goto(500,470); time.sleep(.5)
        for k in ORDER[i:j+1]:
            h.start(k); ring.LOOSE=k in('d1','f4'); getattr(h,k)(); h.stop(k); print(k,h.marks[-1][1],flush=True)
            if k=='d5': h.send('key F11'); time.sleep(6); print('memory saved',os.listdir(L+'/states'),flush=True)
        print('all done')
    except Exception as e: print('PROBLEM',k,repr(e)); grab().crop((OX,OY,OX+640,OY+512)).save(L+'/shots/problem.png')
    finally:
        if h.ff: h.ff.send_signal(signal.SIGINT); h.ff.wait()
        h.close(); awake(0)
