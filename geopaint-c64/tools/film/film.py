# the whole film, from a freshly booted session. exec'd in the server. FAST (set by the caller) rehearses without frames or waits.
import wave,json,time
exec(open(W+'/scripts/draw.py').read())
DUR={}
for l in open(W+'/script.txt'):
    i=l.split('|')[0]; w=wave.open(f'{W}/voice/{i}.wav'); DUR[i]=w.getnframes()/w.getframerate()
EV=[]; END=[0]; LAST=[None,0]
def now(): return v.frames/30
def wait(t):
    if FAST: return
    while v.frames/30<t: v.tick()
def say(i,gap=.3):
    wait(END[0]+gap); EV.append(['say',now(),i]); LAST[0]=i; LAST[1]=now(); END[0]=now()+DUR[i]
    print(i,round(now(),1),flush=True)
def at(f): wait(LAST[1]+DUR[LAST[0]]*f)
def hold(x=.2): wait(END[0]+x)
def cam(cx=160,cy=100,w=380,t=1.0): EV.append(['cam',now(),cx,cy,w,t])
def shot(n):
    v.shot(n,scale=1)
def FACE(): cam(124,99,232,1.2)
def WIN(): cam(180,87,282,1.2)
def ALL(): cam(160,100,380,1.2)
def TXT(): cam(236,92,240,1.2)
def u(x,y): return (75-x,34+y)          # a point of the left half face: x from the middle, y from the top
def poly(*p): lines([u(*q) for q in p])
def key_type(s): v.type(s,gap=7)
def font(y):
    menu('fonts',60); item(140,90,150); item(217,y,150)
def box(a,b): tool('box',24); two(a,b,24)
def textbox(a,b):
    v.click(*P(*a),gap=8); v.tick(45); v.move(*P(*b)); v.tick(45); v.press(6,50)
# ---------
v.rec=None; v.move(150,90)
if not FAST: v.rec=open(W+'/rec/film.bin','wb'); v.frames=0; v.out=0.; v.last=None; v.grab()
ALL(); say('01a',.4); v.move(20,71); v.move(90,60); v.move(60,178); v.move(40,30)
say('01b'); at(.1); v.move(30,60); at(.4); v.move(60,180); at(.6); v.move(100,8); at(.85); v.move(150,90); shot('s01')
say('02a'); menu('options',50); item(90,62,120); shot('s02a')
say('02b'); cam(190,128,300); tool('color',30); paint(9,30); shot('s02b')
say('03a'); WIN(); tool('text',30); textbox((68,9),(224,37)); shot('s03a')
say('03b'); ALL(); at(.25); font(90); shot('s03b')
say('03c'); cam(184,70,240); key_type('    WANTED'); v.tick(30); shot('s03c'); hold(.2)
say('04a'); ALL(); tool('color',30); paint(0,30); tool('line',30); shot('s04a')
say('04b'); FACE(); poly((0,20),(18,22),(34,3),(48,1),(54,14),(50,34),(58,54),(68,68),(54,70),(60,82),(36,88),(14,102),(0,106)); shot('s04b')
say('04c'); cam(60,75,200); poly((35,10),(46,8),(46,24),(35,10))
say('04d'); FACE(); poly((0,42),(18,32),(38,34),(58,54)); shot('s04d')
say('05a'); cam(75,95,200); poly((3,50),(16,40),(38,42),(57,57),(48,68),(30,70),(12,62),(3,50)); shot('s05a')
say('05b'); ALL(); at(.2); pat(1); tool('fill',30); at(.6); cam(75,95,200); v.click(*P(*u(9,54)),gap=40); v.click(*P(*u(48,56)),gap=40); shot('s05b')
say('06a'); pat(0); tool('fell',30); cam(70,98,200); two(u(32,47),u(18,61),30); pat(1); tool('fell',30); two(u(29,50),u(22,58),30); shot('s06a')
say('06b'); pat(0); tool('frect',30); two(u(25,52),u(24,53),30); shot('s06b')
say('06c'); ALL(); pat(8); tool('fill',30); FACE(); v.click(*P(*u(43,13)),gap=30); tool('line',24); poly((14,90),(66,93)); poly((14,95),(62,105))
pat(1); tool('spray',30); v.click(*P(*u(55,72)),gap=8); v.move(*P(*u(48,80)),speed=30); v.move(*P(*u(40,82)),speed=30); v.press(); v.tick(20); shot('s06c')
say('07a'); FACE(); hold(.4)
say('07b'); ALL(); box((6,32),(75,142)); shot('s07b'); at(.55); menu('edit',50); item(65,34,200); shot('s07c')
say('07c'); box((76,32),(145,142)); menu('edit',50); item(65,48,200); shot('s07d')
say('07d'); cam(150,90,260); v.move(150,80); hold(.1); v.click(95,110,gap=30); v.tick(150); shot('s07e')
say('07e'); ALL(); at(.3); v.click(132,181,gap=250); shot('s07f')
say('07f'); FACE(); hold(.6)
say('08a'); pat(1); tool('fell',30); FACE(); two((72,54),(79,86),40); tool('spray',30)
v.click(*P(48,60),gap=8); v.move(*P(60,57),speed=45); v.move(*P(64,62),speed=45); v.press(); v.tick(12)
v.click(*P(87,62),gap=8); v.move(*P(91,57),speed=45); v.move(*P(103,60),speed=45); v.press(); v.tick(20); shot('s08a')
say('08b'); tool('fell',30); two((68,117),(83,126),30); tool('line',24); two((75,126),(75,131),8); two((75,131),(68,136),8); two((76,131),(83,136),20); shot('s08b')
if not FAST:
    v.rec.flush(); CK=(v.rec.tell(),list(EV),END[0],list(LAST),v.frames,v.out,v.last,v.pos); v.dump('pre09')
exec(open(W+'/scripts/filmB.py').read())
