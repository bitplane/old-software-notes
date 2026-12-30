"""CADPAK-64 by keyboard on top of bm.py. Letters go through the KERNAL's key buffer; CTRL, C=, F1-F7 are real keys held in VICE's window."""
import os,sys,re,subprocess,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from bm import *
from PIL import Image
F=os.getcwd()+'/'
KEY=dict(R=13,DOWN=17,UP=145,RIGHT=29,LEFT=157,HOME=19,DEL=20,LARR=95,F1=133,F3=134,F5=135,F7=136,F4=138)
PAL=eval(open(F+'pal.txt').read())[:16] if os.path.exists(F+'pal.txt') else None
class Cad(Bm):
    win=None
    def text(s):
        v=s.mem(0x400,0x7e7)
        def ch(c):
            c&=127
            return '@' if c==0 else chr(96+c) if c<27 else chr(c) if 32<=c<91 else '#'
        t=''.join(ch(c) for c in v); return '\n'.join(t[i:i+40].rstrip() for i in range(0,1000,40))
    def io(s,a): return s.cmd(1,struct.pack('<BHHBH',0,a,a,0,s.IO))[2]
    IO=0
    def gfx(s): return bool(s.io(0xd011)&0x20)
    def show(s,tag=''): print('--',tag,'[graphic]' if s.gfx() else '\n'+'\n'.join(l for l in s.text().split('\n') if l.strip()),flush=True)
    def until(s,pat,sec=60,step=.1):
        "pat: text to wait for, or None for the graphic screen"
        t=0
        while t<sec:
            g=s.gfx()
            if (pat is None and g) or (pat is not None and not g and re.search(pat,s.text(),re.I)): return True
            s.wait(step); t+=step
        s.show('TIMEOUT %s'%pat); s.png('err'); raise SystemExit(1)
    def png(s,f):
        a=s.shot(); I=Image.fromarray(np.ascontiguousarray(a),'P'); I.putpalette(sum(map(list,PAL),[])); I.save(F+'shots/'+f+'.png')
    def type(s,t,gap=.16):
        for tok in re.findall(r'\{[A-Z0-9]+\}|.',t):
            c=KEY[tok[1:-1]] if len(tok)>1 else ord(tok)
            if len(tok)==1:
                if 'a'<=tok<='z': c-=32
                elif 'A'<=tok<='Z': c+=128
            s.cap(tok); s.keys(bytes([c])); s.wait(gap)
    def cap(s,t): pass
    def focus(s):
        "close VICE's start-up error boxes, then give the main window the keyboard"
        for i in range(4):
            w=subprocess.run(['xdotool','search','--onlyvisible','--name','VICE Error'],capture_output=True,text=True).stdout.split()
            if not w: break
            subprocess.run(['xdotool','windowactivate','--sync',w[-1]],timeout=10); subprocess.run(['xdotool','key','--clearmodifiers','Escape']); time.sleep(.4); s.tick(20)
            subprocess.run(['xdotool','windowunmap',w[-1]],timeout=10); s.tick(10)
        s.win=subprocess.check_output(['xdotool','search','--name',r'VICE \(C64SC\)']).split()[-1].decode()
        subprocess.run(['xdotool','windowactivate','--sync',s.win],timeout=10); subprocess.run(['xdotool','windowfocus','--sync',s.win],timeout=10); s.tick(10)
    def real(s,key,hold=.1,after=.2,cap=None):
        "a real key in VICE's window: the C64 runs free for that moment, a key is not seen while the monitor holds it"
        if not s.win: s.focus()
        s.cap(cap or key)
        s.cmd(0x15,struct.pack('<IB',s.cpn,0)); s.cmd(0xaa); time.sleep(.04)
        subprocess.run(['xdotool','keydown',key]); time.sleep(hold); subprocess.run(['xdotool','keyup',key]); time.sleep(.06)
        s.cmd(0x81); s.cmd(0x15,struct.pack('<IB',s.cpn,1)); s.go()
        s.wait(after)
    @classmethod
    def start(c,snap=None):
        b=c(); b.cmd(0x81)
        if snap: b.load(F+snap+'.vsf')
        b.setirq(); return b
    def snap(s,f): s.save(F+f+'.vsf')
    def pt(s,a,rel='a',gap=.2,look=.3):
        s.real('Tab',.12,.1,cap='C='); s.until('crsr'); s.wait(look); s.type(rel); s.until('x,y',20); s.wait(look); s.type(a,gap); s.wait(look); s.type('{R}'); s.wait(.3); s.until(None)
        s.wait(.2)
    def f1(s):
        "back to the main menu"
        for i in range(5):
            s.real('F1',.12,.5)
            for j in range(20):
                if not s.gfx() and 'screen2=' in s.text(): s.wait(.3); return
                if j==8 and s.gfx() and i>0: s.real('F5',.1,.3)
                s.wait(.2)
            print('F1 again',flush=True)
        s.show('no main menu'); s.png('err'); raise SystemExit(1)
    def mm(s,c,exp,sec=20):
        "two letters from the main menu; F1 and again if it is deaf"
        for i in range(3):
            s.type(c,.25); t=0
            while t<sec:
                g=s.gfx(); x='' if g else s.text()
                if (exp is None and g) or (exp and not g and 'screen2=' not in x and re.search(exp,x,re.I)): s.wait(.3); return
                if t>6 and not g and 'screen2=' in x: break
                s.wait(.2); t+=.2
            print('deaf, again',c,flush=True); s.f1()
        s.show('no '+c); s.png('err'); raise SystemExit(1)
    def look(s,f,sec=1.0):
        if not s.gfx(): s.real('F7',.12,.3); s.until(None)
        s.wait(sec); s.png(f)
    def cur(s,x,y):
        "steps of the drawing cursor: x right, y up"
        for i in range(abs(x)): s.type('{RIGHT}' if x>0 else '{LEFT}',.12)
        for i in range(abs(y)): s.type('{UP}' if y>0 else '{DOWN}',.12)
