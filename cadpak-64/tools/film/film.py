"""Films the whole drawing in one go. python3 film.py   (inside the sandbox, beside x64sc; see run.sh)"""
import wave,zlib,json,struct,time,subprocess
from cp import *
T0=time.time()
LINES={l.split('|')[0]:float(l.split('|')[2]) for l in open('script.txt') if l[0]!='#'}
def vlen(i):
    w=wave.open('voice/%s.wav'%i); return w.getnframes()/w.getframerate()
class Rec:
    def __init__(s,f): s.f=open(f,'wb'); s.n=0
    def write(s,b):
        z=zlib.compress(b,1); s.f.write(struct.pack('<I',len(z))+z); s.n+=1
# views on the drawing: centre x, centre y, width, in C64 screen dots
FULL=(160,100,400); WHEEL=(82,146,200); LOWER=(130,148,240); HANDLES=(180,96,300); BRACE=(180,118,230); GRIPS=(232,60,200); TITLE=(96,46,220); NOTE=(228,112,220)
class Film(Cad):
    end=0; cue=None
    def now(s): return s.rec.n/30 if s.rec else 0
    def say(s,i):
        s.sp=1
        if s.now()<s.end: s.wait(s.end-s.now())
        s.end=s.now()+vlen(i)+LINES[i]; s.cue.append([s.rec.n,'say',i]); print(round(s.now(),1),i,round(time.time()-T0),flush=True)
    def at(s,t,i):
        d=s.end-vlen(i)-LINES[i]+t-s.now()
        if d>0: s.wait(d)
    def view(s,v): s.cue.append([s.rec.n,'view',list(v)])
    def cap(s,t):
        if s.rec: s.cue.append([s.rec.n,'key',{'{R}':'RETURN','Tab':'C=','Control_L':'CTRL','Return':'RETURN',' ':'SPACE'}.get(t,t.upper() if len(t)==1 else t)])
    def cmdname(s,n): s.cue.append([s.rec.n,'cmd',n])
    def pt(s,a,gap=.19):
        for i in range(4):
            s.real('Tab',.1,.1,cap='C=' if i==0 else '')
            t=0
            while t<3 and not (not s.gfx() and 'crsr' in s.text()): s.wait(.1); t+=.1
            if t<3: break
            print('C= again',a,flush=True)
        s.wait(.3); s.type('a'); s.until('x,y',20); s.wait(.3); s.type(a,gap); s.wait(.5); s.type('{R}'); s.wait(.3); s.until(None); s.wait(.5)
    def peek(s):
        for i in range(4):
            s.real('F7',.1,.4)
            if s.gfx(): return
            print('F7 again',subprocess.run('xdotool getwindowfocus getwindowname; xdotool search --onlyvisible --name VICE | while read w; do xdotool getwindowname $w; xdotool getwindowgeometry $w; done',shell=True,capture_output=True,text=True).stdout,flush=True)
    def back(s):
        for i in range(4):
            s.real('F5',.1,.6)
            if not s.gfx() and 'screen2=' in s.text(): return
            s.f1()
            if not s.gfx() and 'screen2=' in s.text(): return
    def lines(s,*pp):
        for p in pp: s.pt(p)
    def menu(s,c,exp,name): s.cmdname(name); s.mm(c,exp)
    def line(s,slope):
        s.menu('li','dash','LINE'); s.wait(.6); s.type(slope); s.wait(1); s.type('a'); s.until(None); s.wait(.4)
    def text_(s,at,t):
        s.menu('te','quit','TEXT'); s.wait(.4); s.type('3'); s.until('normal'); s.wait(.5); s.type('n'); s.until(None); s.wait(.3); s.pt(at); s.type(t,.22); s.wait(1); s.f1()

def film(b):
    import os
    if os.environ.get('SHORT') or os.path.exists('short'):
        b.wait(1); b.peek(); b.back(); b.wait(30); b.peek(); b.back(); return
    b.view(FULL); b.wait(.5); b.say('a3'); b.wait(1)
    b.say('b1'); b.cmdname('CLEAR'); b.type('c',.5); b.type('l',.5); b.until('yes'); b.wait(1); b.type('y'); b.until('color'); b.at(3.6,'b1'); b.type('1',.4); b.type('{R}'); b.wait(1.4); b.type('2',.4); b.type('{R}'); b.until('mall'); b.at(6.6,'b1'); b.type('s'); b.wait(1.2)
    b.say('b2'); b.wait(1.2); b.type('{R}'); b.wait(1); b.type('{R}'); b.at(3.2,'b2'); b.type('in',.35); b.type('{R}'); b.wait(1); b.at(6.2,'b2'); b.type('16',.4); b.wait(.6); b.type('{R}'); b.until('screen2=',60); b.wait(.5)
    b.say('b3'); b.wait(1); b.peek(); b.wait(2); b.back()
    b.say('c1'); b.at(1,'c1'); b.line('s')
    b.say('c2'); b.pt('2,2',.45)
    b.say('c3'); b.pt('71,2',.3); b.wait(1.5); b.f1()
    b.say('d1'); b.view(WHEEL); b.menu('ci',None,'CIRCLE'); b.wait(.5); b.pt('16,14'); b.pt('28,14'); b.wait(1.5)
    b.say('d2'); b.view(FULL); b.wait(2.5); b.view(WHEEL)
    b.say('d3'); b.pt('26,14'); b.wait(2); b.pt('18,14'); b.wait(2.5); b.f1()
    b.say('e1'); b.menu('ra',None,'RAYS'); b.wait(.5); b.lines('16,14','26,14','21,22.7','11,22.7','6,14','11,5.3','21,5.3'); b.wait(1.5); b.f1()
    b.say('e2'); b.menu('fi','solid','FILL'); b.wait(.8); b.type('s'); b.until(None); b.pt('27,14'); b.wait(5); b.f1()
    b.say('f1'); b.view(LOWER); b.line('s'); b.lines('16,14','36,10')
    b.say('f2'); b.lines('36,10','37,4','37,4','45,2'); b.wait(1.5); b.f1()
    b.say('g1'); b.view(HANDLES); b.line('d'); b.lines('16,14','62,32','62,32','68,32'); b.wait(1)
    b.say('g2'); b.view(BRACE); b.lines('36,10','44,25'); b.wait(1.5); b.f1()
    b.say('h1'); b.view(HANDLES); b.line('s'); b.lines('16,14','58,40','58,40','64,40'); b.wait(1.5)
    b.say('h2'); b.view(BRACE); b.lines('36,10','41.5,30'); b.wait(2); b.view(HANDLES); b.wait(1); b.f1()
    b.say('i1'); b.view(GRIPS); b.text_('61,30','old 30')
    b.say('i2'); b.text_('58,43.5','new 38'); b.view(TITLE); b.text_('4,48','wheel hoe')
    b.say('j1'); b.view(BRACE); b.cmdname(''); b.peek(); b.wait(3.5); b.view(LOWER); b.wait(2); b.view(BRACE)
    b.say('j2'); b.wait(2.5); b.view(HANDLES); b.wait(3); b.back()
    b.say('j3'); b.view(NOTE); b.text_('47,20','brace 20 3/4'); b.wait(1)
    b.say('k1'); b.menu('di','validate','DISK'); b.at(1.8,'k1'); b.type('u',.3); b.until('dev'); b.wait(1.5); b.type('9',.4); b.type('{R}'); b.wait(1.5)
    b.say('k2'); b.type('s'); b.until('name'); b.wait(1.5); b.type('hoe',.35); b.wait(.6); b.type('{R}'); b.wait(1); b.sp=3; b.until('screen2=',120); b.sp=1; b.wait(1)
    b.say('k3'); b.cmdname(''); b.view(FULL); b.peek(); b.wait(2.5); b.view(HANDLES)
    b.say('k4'); b.wait(2); b.view(BRACE); b.wait(2.5); b.view(FULL); b.wait(5)

b=Film.start('main0'); b.wait(.5); b.focus(); b.cue=[]; b.rec=Rec('raw/film.raw'); b.acc=0
try: film(b)
finally:
    json.dump(b.cue,open('raw/film.json','w')); b.rec.f.close(); print('frames',b.rec.n,flush=True); b.rec=None
b.png('end'); b.cmd(0xbb); time.sleep(2)
