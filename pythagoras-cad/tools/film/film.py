import sys,os,time,json,math,select,signal,subprocess as sp
from pathlib import Path
here=Path(__file__).resolve().parent; sys.path.insert(0,str(here))
from script import BEATS
W=here.parent
dur=json.loads((W/'voice/dur.json').read_text())
os.environ['DISPLAY']=':375'
name=sys.argv[1]; first=BEATS[0][0]; last=BEATS[-1][0]
names=[b[0] for b in BEATS]; beats=BEATS[names.index(first):names.index(last)+1]
out=W/'take'; stills=out/name; stills.mkdir(parents=True,exist_ok=True)
def xdo(*a): return sp.check_output(['xdotool',*map(str,a)],text=True)
pos=None
def glide(x,y,speed=850):
    global pos
    if pos is None:
        l=xdo('getmouselocation').split(); pos=(int(l[0][2:]),int(l[1][2:]))
    sx,sy=pos; dist=math.hypot(x-sx,y-sy)
    if dist<1: return
    T=max(.18,min(1.0,dist/speed)); t0=time.monotonic()
    while True:
        u=min(1,(time.monotonic()-t0)/T); e=u*u*(3-2*u)
        xdo('mousemove',round(sx+(x-sx)*e),round(sy+(y-sy)*e))
        if u>=1: break
        time.sleep(.02)
    pos=(x,y)
def unclip():
    for l in sp.check_output(['xwininfo','-root','-children'],text=True).splitlines():
        if '(has no name): ()  1280x720+0+0' in l: sp.run(['xdotool','windowunmap',l.split()[0]])
def garble():
    raw=sp.check_output(['import','-window','root','-crop','300x150+488+262','-depth','8','rgb:-'])
    n=len(raw)//3; px=[raw[i:i+3] for i in range(0,len(raw),3)]
    return sum(1 for p in px if sum(p)<240)/n, sum(1 for p in px if p[2]>140 and p[0]<80)/n
def press():
    unclip(); time.sleep(.05); xdo('mousedown',1); time.sleep(.12); xdo('mouseup',1)
log=[]; rec=sp.Popen([sys.executable,str(here/'capture.py'),str(out/f'{name}.mkv')],stdout=sp.PIPE,text=True)
F0=float(rec.stdout.readline())
now=lambda: time.monotonic()-F0
try:
    time.sleep(.5)
    for bi,(bn,line,acts) in enumerate(beats):
        b={'name':bn,'t0':now(),'z':[],'marks':[]}; log.append(b); print(bn,round(b['t0'],1),flush=True)
        for a in acts:
            op=a[0]
            if op=='z': b['z'].append((now(),a[1],a[2],a[3]))
            elif op=='F': b['z'].append((now(),0,0,1239))
            elif op=='c': glide(a[1],a[2]); time.sleep(.1); press(); b['marks'].append((now(),a[1],a[2])); time.sleep(.45)
            elif op=='sc': xdo('keydown','shift'); glide(a[1],a[2]); time.sleep(.2); press(); time.sleep(.3); xdo('keyup','shift'); time.sleep(.4)
            elif op=='dbl': glide(a[1],a[2]); unclip(); time.sleep(.1); xdo('click','--repeat',2,'--delay',120,1); time.sleep(.45)
            elif op=='m': glide(a[1],a[2]); time.sleep(.15)
            elif op=='md': glide(a[1],a[2]); unclip(); time.sleep(.15); xdo('mousedown',1); time.sleep(.3)
            elif op=='mu': xdo('mouseup',1); time.sleep(.45)
            elif op=='k': xdo('key','--delay',150,*a[1:]); time.sleep(.6)
            elif op=='t': xdo('type','--delay',110,'--',a[1]); time.sleep(.35)
            elif op=='w': time.sleep(a[1])
            else: raise ValueError(op)
        if bn=='ask':
            for attempt in range(4):
                time.sleep(1.2)
                dark,blue=garble()
                print('area dialog dark',round(dark,3),'blue',round(blue,3),flush=True)
                if dark<.08 and blue<.04: break
                xa=b['marks'][-1][0]-1.0
                xdo('key','Return'); time.sleep(1.0); glide(416,33); press(); time.sleep(1.0); glide(450,361); press(); b['marks'].append((now(),450,361)); time.sleep(.3)
                b.setdefault('cut',[]).append((xa,now()+0.9))
        b['acted']=now()
        end=b['t0']+.15+dur[bn]+.35
        if end>now(): time.sleep(end-now())
        b['t1']=now()
        sp.run(['import','-window','root',str(stills/f'{bi:02}-{bn}.png')])
    time.sleep(1.5)
finally:
    rec.send_signal(signal.SIGINT); rec.wait(timeout=30)
    (out/f'{name}.json').write_text(json.dumps(log))
