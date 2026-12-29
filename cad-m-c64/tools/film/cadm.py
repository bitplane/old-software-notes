"""CAD-M's menus by joystick, on top of bm.py. All times are the C64's own seconds."""
import os,sys; from bm import *; from PIL import Image
PAL=eval(open('pal.txt').read())[:16]
M2={}
for c,col in enumerate(['tcoor fcoor f0coor plus oand oonly minus center follow','drag box tip strtch circle grow cube move1 all duplct enclos',
  'addpnt delpnt delpln col1 col2 col3','sketch - - - bndry pers0 pers1 pers2','deflt left right top under back front']):
    for r,n in enumerate(col.split()): M2[n]=(c,r)
B2={'exit':(0,1),'exclr':(0,0),'colchg':(2,4),'face1':(2,3),'face2':(2,2),'abface':(2,1),'pers3':(3,3),'show':(3,2),'dots':(3,1),'hide':(3,0),
  'menu3':(4,3),'disc':(4,2),'new':(4,1),'fdrag':(4,0)}
M1=dict(enter='up+left',putpnt='left',slide='down+left',menu2='up',cursor='',rotate='down',coords='up+right',mag='right',clockws='down+right')
class Cad(Bm):
    fast=False; st=.10; sr=.13
    def png(s,f):
        I=Image.fromarray(s.shot().copy(),'P'); I.putpalette(sum(map(list,PAL),[])); I.save('shots/'+f+'.png')
    def m1(s,n,hold=.2,after=.5):
        d=M1[n]
        if d: s.stick(d); s.wait(.35)
        s.stick((d+'+' if 0 else '')+'fire'); s.wait(hold); s.stick(); s.wait(after)
    def held(s,n,moves):
        d=M1[n]
        if d: s.stick(d); s.wait(.35)
        s.stick('fire'); s.wait(.3)
        for dr,sec in moves: s.stick('fire+'+dr if dr else 'fire'); s.wait(sec); s.stick('fire'); s.wait(.12)
        s.stick(); s.wait(.6)
    def type(s,t,gap=.16):
        for c in t: s.keys(c.encode() if c!='\n' else b'\r'); s.wait(gap)
    def ft(s,v): return '%+06d'%round(v*1000)
    def coords(s,x,y,z,gap=.16):
        s.m1('coords',after=.6); s.type(s.ft(x)+s.ft(y)+s.ft(z),gap); s.wait(.35); s.type('\n'); s.wait(.6)
    def pos(s): return s.mem(0xb3,0xb3)[0],s.mem(0xb2,0xb2)[0]
    def to(s,c,r):
        for _ in range(4):
            p=s.pos()
            if p==(c,r): return
            for ax,g in ((0,c),(1,r)):
                for _ in range(abs(g-p[ax])): s.push(('left','right')[g>p[ax]] if ax==0 else ('up','down')[g>p[ax]],s.st,s.sr)
            s.wait(.05)
    def m2on(s,n):
        c,r=M2[n] if n in M2 else (B2[n][0],11-B2[n][1]); s.to(c,13+r)
    def fire(s,hold=.18,after=.6): s.stick('fire'); s.wait(hold); s.stick(); s.wait(after)
    def m2(s,n,look=.25,after=.9):
        s.m1('menu2',after=.7); s.m2on(n); s.wait(look); s.fire(after=after)
    @classmethod
    def start(c,snap='main_nd'):
        b=c(); b.load(os.getcwd()+'/'+snap+'.vsf'); b.stick(); b.setirq(0x73ec); b.wait(.3); return b
    def snap(s,f): f=os.getcwd()+'/'+f+'.vsf'; s.cmd(0x41,struct.pack('<BBB',1,0,len(f))+f.encode())
    CG=None
    def text(s,row,col,n):
        "reads n characters from the bitmap with the C64's own character set"
        if s.CG is None: s.CG=np.unpackbits(np.frombuffer(open('roms/chargen-901225-01.bin','rb').read()[:512],np.uint8)).reshape(64,64)
        im=s.shot()[VB+row*8:VB+row*8+8,HB+col*8:HB+(col+n)*8]; o=''
        for i in range(n):
            c=im[:,i*8:i*8+8].ravel(); m=(c!=np.bincount(c).argmax()).astype(np.uint8)
            e=[min((g!=m).sum(),(g==m).sum()) for g in s.CG]; j=int(np.argmin(e)); o+=chr(64+j) if j<32 else chr(j)
        return o
    def horoz(s):
        t=s.text(21,6,7)
        try: return float(t)
        except ValueError: return None
    def size(s,dr,want,lim=20):
        "hold CURSOR and push until HOROZ reads what we want"
        s.stick('fire'); s.wait(.3); s.stick('fire+'+dr); t=0; up=dr=='down'
        while t<lim:
            s.tick(3); t+=.05; h=s.horoz()
            if h is not None and (h>=want if up else h<=want): break
        s.stick('fire'); s.wait(.15); s.stick(); s.wait(.6); print('size',want,s.horoz(),'in',round(t,2),flush=True)
    def xyz(s): return s.text(22,24,16),s.text(23,24,16),s.text(24,24,16)
    def size(s,dr,want,first,lim=60):
        "hold CURSOR, push for FIRST seconds, then short pushes until HOROZ reads what we want"
        up=dr=='down'; s.stick('fire'); s.wait(.3); s.stick('fire+'+dr); s.wait(first); s.stick('fire'); s.wait(.5); t=0; h=s.hz(); print('first',first,h,flush=True)
        while t<lim:
            left=(want-h) if up else (h-want)
            if left<=0.06: break
            s.stick('fire+'+dr); s.tick(4 if left<.4 else 12); s.stick('fire'); s.wait(.3); h=s.hz(); t+=1
        s.wait(.2); s.stick(); s.wait(.6); print('size',want,h,'pushes',t,flush=True)
    def hz(s):
        for _ in range(60):
            h=s.horoz()
            if h is not None: return h
            s.tick(2)
        return 0
