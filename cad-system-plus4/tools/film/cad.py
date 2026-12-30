"""CAD System C+4 by keyboard on top of bm.py (xplus4)."""
import os,sys,re,struct,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from bm import *
F=os.getcwd()+'/'
class Cad(Bm):
    def text(s):
        v=s.mem(0x0c00,0x0fe7)
        def ch(c):
            c&=127
            return '@' if c==0 else chr(96+c) if c<27 else chr(c) if 32<=c<91 else '#'
        t=''.join(ch(c) for c in v); return '\n'.join(t[i:i+40].rstrip() for i in range(0,1000,40))
    def gfx(s): return bool(s.mem(0xff06,0xff06)[0]&0x20)
    def show(s,tag=''): print('--',tag,'[graphic]' if s.gfx() else '\n'+'\n'.join(l for l in s.text().split('\n') if l.strip()),flush=True)
    def until(s,pat,sec=60,step=.2):
        t=0
        while t<sec:
            g=s.gfx()
            if (pat is None and g) or (pat is not None and not g and re.search(pat,s.text(),re.I)): return True
            s.wait(step); t+=step
        s.show('TIMEOUT %s'%pat); s.png('err'); raise SystemExit('timeout')
    def palette(s):
        b=s.cmd(0x91,b'\x01'); n,=struct.unpack('<H',b[:2]); o=2; p=[]
        for i in range(n): l=b[o]; p.append(tuple(b[o+1:o+4])); o+=1+l
        return p
    def png(s,f):
        from PIL import Image
        a=s.shot(); I=Image.fromarray(np.ascontiguousarray(a),'P'); I.putpalette([v for c in s.palette() for v in c]); I.save(F+'shots/'+f+'.png')
    def cap(s,t): pass
    def type(s,t,gap=.1):
        for c in t:
            o=13 if c=='\n' else 17 if c=='v' and False else ord(c)
            if 'a'<=c<='z': o-=32
            s.cap(c); s.keys(bytes([o])); s.wait(gap)
    def key(s,name,gap=.15):
        s.cap(name); s.keys(bytes([dict(RETURN=13,DOWN=17,SPACE=32)[name]])); s.wait(gap)
    def item(s,k,gap=.14):
        "main menu: k times cursor down, RETURN"
        for i in range(k): s.key('DOWN',gap)
        s.wait(.3); s.key('RETURN',.3)
    @classmethod
    def start(c):
        b=c(); b.cmd(0x81); b.setirq(); return b
