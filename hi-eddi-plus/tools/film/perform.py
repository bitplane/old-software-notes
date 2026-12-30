# perform.py SEGMENT...  plays one or more segments, each from the snapshot the one before it left. FAST=1 rehearses.
from he import *
import json,wave
FAST=os.environ.get('FAST')=='1'
print=__import__('functools').partial(print,flush=True)
DUR={}
for l in open(W+'/script.txt'):
    i=l.split('|')[0].strip(); f=f'{W}/voice/{i}.wav'
    if os.path.exists(f): w=wave.open(f); DUR[i]=w.getnframes()/w.getframerate()
class Take(He):
    def begin(s,name):
        s.name=name; s.ev=[]; s.out=0.; s.sp=1.; s.end=0; s.fast=FAST; s.record(f'{W}/rec/{name}.bin'); s.grab()
    def tick(s,n=1):
        if s.rec is None: return Vice.tick(s,n)
        rec=s.rec
        for _ in range(n):
            s.rec=None; Vice.tick(s,1); s.rec=rec; s.out+=1/s.sp
            if not FAST and int(s.out/2)+1>s.frames: s.grab()
    def say(s,i,gap=.35):
        s.until(s.end+gap*60); s.ev.append(['say',s.out/60,i]); s.end=s.out+DUR[i]*60; print(i,round(s.out/60,1))
    def until(s,o):
        if FAST: return
        sp,s.sp=s.sp,1.
        while s.out<o: s.tick()
        s.sp=sp
    def at(s,frac): # wait until this part of the current line has been spoken
        i=[e for e in s.ev if e[0]=='say'][-1]; s.until(i[1]*60+DUR[i[2]]*60*frac)
    def hold(s,extra=.3): s.until(s.end+extra*60)
    def cam(s,cx=None,cy=None,w=380,t=1.0): s.ev.append(['cam',s.out/60,cx or 162,cy or 100,w,t])
    def finish(s,snap=True):
        s.rec.close(); s.rec=None; json.dump(dict(frames=s.frames,ev=s.ev),open(f'{W}/rec/{s.name}.json','w'))
        s.shot('a_'+s.name)
        if snap: s.dump('s_'+s.name)
def box(*a): return [(a[0],a[1]),(a[2],a[3])]
def rot(p,a):
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); x,y=p; return round(160+x*c-y*s),round(72+x*s+y*c)
WIN=((90,3),(228,140))
def lines(v,pts,t=None):
    for a,b in pts: v.ln(*a,*b,t)

def s01(v): # title and questions
    v.begin('01c'); v.cam(160,100,300,0); v.cam(160,100,260,6); v.say('01c',.4); v.hold(.5); v.finish(False)
def s01d(v):
    v.begin('01d'); v.cam(160,70,344,0); v.say('01d',.5); v.at(.38)
    for f in (.5,.68,.9): v.press_key('J'); v.at(f)
    v.hold(.6); v.sp=60.; v.idle(9000); v.tick(120); v.sp=1.; v.cam(t=.01); v.tick(30); v.finish()
def s02(v):
    v.begin('02'); v.m(160,100); v.say('02a')
    for n in ('line','circle','move','get','text','bf5'): v.m(*F[n],.9); v.tick(6)
    v.say('02b'); v.m(*F['tb1'],1.2); v.tick(10); v.at(.75); v.m(*F['tb6'],1.3); v.at(.95); v.press(gap=20); v.idle(); v.tick(30)
    v.say('02c'); v.tab(); v.m(*F['tf6'],.8); v.at(.6); v.m(*F['tf1'],1.); v.at(.92); v.press(gap=20); v.idle(); v.tick(30); v.hold(); v.finish()
def s03(v):
    v.begin('03'); v.say('03a'); v.pick('line',1.1); v.pt(0,176,1.1); v.pt(319,176,1.6); v.cam(160,110,300)
    v.say('03b'); v.ln(132,176,143,80); v.ln(187,176,176,80)
    v.say('03c'); v.cam(160,90,230); v.ln(138,80,181,80)
    P=[(138,80),(143,66),(152,57),(167,57),(176,66),(181,80)]
    for a,b in zip(P,P[1:]): v.pt(*a,.35); v.pt(*b,.6)
    v.cam(); v.say('03d'); v.pick('rec',1.); v.cam(160,120,230); v.ln(152,144,167,175,.9); v.ln(152,100,167,115,.9); v.hold(); v.finish()
def s04(v):
    v.begin('04'); v.cam(); v.say('04a'); v.at(.3); v.pick('3',1.2); v.tick(20); v.at(.66); v.pick('copy2',1.); v.tick(20)
    v.say('04b'); v.pick('circle',1.1); v.at(.45); v.pt(160,72,.9); v.pt(160,152,1.4)
    v.say('04c'); v.cam(160,120,230,1.5); v.m(178,150,.9); v.m(140,150,1.); v.m(184,156,.8); v.hold()
    v.say('04d'); v.cam(); v.pick('2',1.1); v.pick('circle',1.); v.pt(160,72,.9); v.pt(160,136,1.1)
    v.say('04e'); v.cam(160,130,200,1.3); v.m(172,140,.8); v.m(148,140,.9); v.m(172,140,.9); v.hold(); v.finish()
def s05(v):
    v.begin('05'); v.cam(); v.say('05a'); v.pick('circle',1.); v.pt(272,40,.8); v.pt(272,25,.6); v.pick('paint',.9)
    v.pt(272,40,.9); v.pt(160,160,.9); v.pt(60,190,.9)
    v.say('05b'); v.at(.45); v.pick('bf7',1.1); v.cam(240,60,220); sweep(v,260,28,284,52); v.cam()
    v.say('05c'); v.at(.4); v.pick('bf5',1.1); sweep(v,4,180,316,196,170)
    v.say('05d'); v.pick('bf8',.9); v.cam(160,110,240); sweep(v,156,148,164,172,90); v.pick('bf10',.9); sweep(v,148,60,172,60); sweep(v,140,68,180,76); v.hold(); v.finish()
def s06(v):
    v.begin('06'); v.cam(); v.say('06a'); v.pick('line',.9); v.ln(266,175,266,148,.5); v.ln(270,175,270,148,.5); v.pick('spray',.9); v.cam(230,110,240)
    v.m(258,120,.7); v.fire=1; q=[(272,117),(279,128),(268,134),(259,130),(266,120),(276,122),(272,132),(260,126)]
    for a in q: v.fast=False; v.move(*a,.75,.2); v.fast=FAST
    v.fire=0; v.tick(12); v.idle(); v.cam(); v.pick('bf13',.9); sweep(v,244,100,292,148,260)
    v.say('06b'); v.pick('rec',.9); v.cam(90,130,220); v.ln(10,152,13,175,.5); v.ln(18,152,21,175,.5); v.cam(); v.pick('line',.8); v.cam(90,130,220); v.ln(8,158,31,158,.5); v.ln(8,168,31,168,.5); v.cam()
    v.say('06c'); v.pick('move',.9); v.cam(110,130,250); v.pt(9,153,.6); v.pt(30,174,.6)
    v.pt(33,153,.7); v.pt(9,153,.6); v.pt(54,174,.7); v.pt(57,153,.6)
    v.cam(); v.pt(9,153,.8); v.pt(54,174,.6); v.pt(201,153,1.1)
    v.hold(); v.finish()
def s07(v):
    v.begin('07'); v.cam(); v.say('07a'); v.pick('text',.9); v.cam(110,63,240); v.m(8,16,.9); v.typ('garden mill'); v.m(8,32,.7); v.typ('4 ft sails'); v.cam(110,120,240); v.m(40,136,.9); v.typ('3 in clear')
    v.key('l',4,ch=12); v.idle(); v.ln(122,140,150,140,.6); v.cam(162,100,380,1.5); v.m(200,120,.8); v.hold(); v.finish()
def s08(v):
    v.begin('08'); v.say('08a'); v.pick('4',1.1); v.tick(20); v.pick('line',1.); v.ln(160,47,160,97,.8); v.ln(135,72,185,72,.8)
    v.say('08b'); v.pick('rec',1.); v.cam(160,85,300)
    for a in ((152,10,168,47),(185,64,222,80),(152,97,168,134),(98,64,135,80)): v.ln(*a,.6)
    v.cam(); v.pick('paint',.9)
    for a in ((160,30),(202,72),(160,114),(118,72)): v.pt(*a,.55)
    v.hold(); v.say('08c'); v.pick('5',1.); v.pick('line',.9); v.cam(160,85,300)
    v.ln(*rot((0,-25),30),*rot((0,25),30),.7); v.ln(*rot((-25,0),30),*rot((25,0),30),.7)
    for k in range(4):
        P=[rot(p,30+90*k) for p in ((-8,-25),(-8,-62),(8,-62),(8,-25),(-8,-25))]
        if k==0: v.say('08x')
        if k==1: v.sp=4.
        for a,b in zip(P,P[1:]): v.ln(*a,*b,.42)
    v.sp=1.; v.cam(); v.pick('paint',.9)
    for k in range(4): v.pt(*rot((0,-42),30+90*k),.55)
    v.tick(20); v.say('08d'); v.at(.3); v.pick('6',.9); v.pick('copy5',.8); v.tick(15); v.pick('mirror',1.1); v.tick(30); v.hold(); v.finish()
def s09(v):
    v.begin('09'); v.say('09a'); v.at(.15); v.pick('3',1.); v.pick('copy2',.9); v.at(.55); v.pick('or4',1.1); v.tick(50); v.hold(.5)
    v.say('09b'); v.pick('4',.8); v.pick('copy2',.7); v.pick('or5',.7); v.tick(20); v.pick('5',.8); v.pick('copy2',.7); v.pick('or6',.7); v.tick(30); v.hold(); v.finish()
def s10(v):
    v.begin('10'); v.say('10a'); v.pick('move',.9); v.pt(*WIN[0],.9); v.pt(*WIN[1],1.1); v.tick(10); v.tab(); v.m(*F['seq'],1.); v.press(gap=25); v.at(.72)
    v.key('home',1,ch=147); v.typ('345',14); v.key('ret'); v.idle(); v.cam(); v.tick(10)
    v.say('10b'); v.tab(); v.m(*F['walk'],1.); v.press(gap=0); v.sp=400.
    for h in (2,3,6): v.key('-',hold=h,gap=60)   # it starts far too fast (flicker): slowed at once, left out of the picture
    v.sp=1.; v.tick(60); v.cam(162,100,380,1); v.shot('a_w1'); v.say('10c'); v.hold(1.5)
    v.say('10d'); v.tick(20); v.key('-',hold=10,gap=130); v.at(.6); v.key('+',hold=12,gap=40)
    v.hold(2.); v.shot('a_w2'); v.dump('walk'); v.finish()
def s11(v):
    v.cmd(2,struct.pack('<BHHBH',0,0x1c,0x1c,1,0)+b'\x01')   # tell the drive the disk was changed, as its sensor would
    v.begin('11'); v.cam(); v.say('11a'); v.at(.1); v.key('stop',hold=20); v.idle(); v.tick(20); v.shot('a_x1')
    for k,(n,sh) in enumerate((('mill1','3'),('mill2','4'),('mill3','5'))):
        if k==1: v.say('11b')
        if k==0: v.pick(sh,.8); v.at(.5)
        else: v.pick(sh,.6)
        v.pick0('save',.9); v.tick(40); v.shot('a_x2'); v.key('f',gap=30); v.typ(n); v.key('ret'); v.tick(40); v.sp=16. if k==0 else 30.; v.idle(9000); v.sp=1.; v.tick(20)
    v.hold(); v.finish()
def s12(v):
    v.begin('12'); v.say('11c'); v.pick('6',.8); v.pick0('load',.9); v.tick(30); v.key('f',gap=20); v.typ('mill1'); v.key('ret'); v.tick(40); v.sp=16.; v.idle(9000); v.sp=1.; v.tick(20)
    v.say('12a'); v.m(230,150,1.); v.m(172,140,1.2); v.hold(); v.finish()
def o0(v): v.begin('o0'); v.cam(162,100,380,0); v.tick(150); v.finish(False)
def o1(v): v.begin('o1'); v.pos=(300,100); v.tick(2); v.cam(162,100,380,0); v.say('01a',.6); v.hold(.2); v.finish(False)
def o2(v): v.begin('o2'); v.cam(162,100,380,0); v.say('01b',.1); v.hold(.4); v.finish(False)
def o3(v): v.begin('o3'); v.cam(162,100,380,0); v.cam(162,100,380,5); v.say('12b',.2); v.hold(3.5); v.finish(False)
def press_key(v,c): v.put(0x277,ord(c)); v.put(0xc6,1)
Take.press_key=press_key
def typ(v,t,gap=9): v.type(t,gap+(3 if not FAST else 0))
Take.typ=typ
def pick0(v,n,t): v.tab(); v.m(*F[n],t); v.tick(10); v.press(gap=14)
Take.pick0=pick0
SEG=dict(s01=('title',s01),s01d=('farbe',s01d),s02=('s_01d',s02),s03=('s_02',s03),s04=('s_03',s04),s05=('s_04',s05),s06=('s_05',s06),s07=('s_06',s07),s08=('s_07',s08),s09=('s_08',s09),s10=('s_09',s10),s11=('s_10',s11),s12=('s_11',s12),o1=('s_07',o1),o0=('walk',o0),o2=('walk',o2),o3=('walk',o3))
if __name__=='__main__':
    v=Take(); v.start()
    for n in sys.argv[1:]:
        sn,f=SEG[n]; t=time.time(); v.undump(sn); v.mods=v.fire=0; v.held=None; v.start(); v.tick(2); f(v); print(n,'done',round(time.time()-t),'s',v.frames,'frames',v.frames/30)
    v.quit()
