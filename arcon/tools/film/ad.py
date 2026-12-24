#!/usr/bin/python3
"""ad.py - on the emulator machine: drives ArCon+ in 1280x720 on display :271. Arguments are commands; -f FILE reads them, one a line, and prints
the time of each. PACE=1 moves like a person. REC=NAME records.
c dc r m X Y | dn X Y / mm X Y / up X Y (button held) | k KEYS | t TEXT | f V,V,,V (fields, Tab between; empty = only Tab) | s SEC | shot NAME [geom]
w wd wm X Y .. (plan cm, on the 50 grid) | u ud um X Y .. (plan cm, exact) | off X Y (plan shift in pixels) | fly Y X2 Y2 (tool panel) | drag X Y X2 Y2 (slow) | menu X Y"""
import os,subprocess as S,sys,time,math,signal
os.environ['DISPLAY']=':271'
D=os.path.expanduser('~/tmp/arcon-film'); PACE='PACE' in os.environ
OFF=[0,0]; P=[640,360]; K=.31873; G=[171.4,630.4]; U=[166.6,626.7]
try: exec(open(D+'/cal.py').read())
except FileNotFoundError: pass
def x(*a): S.run(['xdotool',*map(str,a)],check=True)
def move(X,Y,slow=1):
    X=int(round(float(X))); Y=int(round(float(Y))); d=math.dist(P,(X,Y))
    if PACE and d>3 or slow>1:
        n=max(2,int((6+d/28)*slow))
        for i in range(1,n): f=(1-math.cos(math.pi*i/n))/2; x('mousemove',round(P[0]+(X-P[0])*f),round(P[1]+(Y-P[1])*f)); time.sleep(.016)
    P[:]=X,Y; x('mousemove',X,Y); time.sleep(.08)
def at(X,Y,g): return g[0]+K*float(X)+OFF[0], g[1]-K*float(Y)+OFF[1]
def do(cmd):
    op,_,rest=cmd.partition(' '); a=rest.split()
    if op in('c','r','dc'):
        move(*a); b=3 if op=='r' else 1
        for _ in range(2 if op=='dc' else 1): x('mousedown',b); time.sleep(.06); x('mouseup',b); time.sleep(.06)
        time.sleep(.4 if PACE else .2)
    elif op=='m': move(*a)
    elif op=='dn': move(*a); x('mousedown',1); time.sleep(.12)
    elif op=='mm': move(a[0],a[1],float(a[2]) if len(a)>2 else 2)
    elif op=='up': move(a[0],a[1],2); time.sleep(.3); x('mouseup',1); time.sleep(.3)
    elif op=='drag': move(a[0],a[1]); x('mousedown',1); time.sleep(.2); move(P[0]+4,P[1]+2,3); move(a[2],a[3],2.5); time.sleep(.5); x('mouseup',1); time.sleep(.6)
    elif op=='k':
        for k in a: x('key','--delay',30,k); time.sleep(.3 if PACE else .12)
    elif op=='t': x('type','--delay',110 if PACE else 25,'--',rest); time.sleep(.3 if PACE else .15)
    elif op=='f':
        for i,v in enumerate(rest.split(',')):
            if i: x('key','Tab'); time.sleep(.18 if PACE else .1)
            if v: x('key','Home','shift+End'); time.sleep(.12 if PACE else .05); x('type','--delay',110 if PACE else 25,'--',v); time.sleep(.15)
    elif op=='s': time.sleep(float(rest))
    elif op=='shot' and os.environ.get('REC'): print(f'#mark {a[0]}',flush=True)
    elif op=='shot': S.run(['import','-window','root']+(['-crop',a[1]] if len(a)>1 else [])+['+repage','+dither','-colors','200',f'PNG8:{D}/shots/{a[0]}.png'])
    elif op=='off': OFF[:]=map(float,a); open(D+'/off','w').write(rest)
    elif op in('w','wd','wm','u','ud','um'):
        for i in range(0,len(a),2): X,Y=at(a[i],a[i+1],G if op[0]=='w' else U); do({'':'c','d':'dc','m':'m'}[op[1:]]+f' {X} {Y}'); time.sleep(.15)
    elif op=='fly': move(20,a[0]); x('mousedown',1); time.sleep(.1); [ (x('mousemove',20+i,int(a[0])+i),time.sleep(.08)) for i in(3,6,9)]; P[:]=29,int(a[0])+9; time.sleep(.6); move(a[1],a[2]); time.sleep(.4); x('mouseup',1); time.sleep(.4)
    else: raise SystemExit('what is '+cmd)
if __name__=='__main__':
    try: OFF[:]=map(float,open(D+'/off').read().split())
    except (FileNotFoundError,ValueError): pass
    A=sys.argv[1:]; T=A[0]=='-f'; R=os.environ.get('REC'); rec=None
    if R:       # records into rec/R.mkv; the times in the log then count from its first picture
        L=f'{D}/rec/{R}.log'; rec=S.Popen(['nice','ffmpeg','-y','-loglevel','info','-thread_queue_size','512','-f','x11grab','-framerate','30','-video_size','1280x720','-draw_mouse','1','-i',':271+0,0','-c:v','libx264','-preset','ultrafast','-threads','4','-crf','4','-pix_fmt','yuv444p',f'{D}/rec/{R}.mkv'],stdin=S.DEVNULL,stderr=open(L,'w'))
        t=time.time()
        while time.time()-t<10 and 'Output #0' not in open(L).read(): time.sleep(.02)
    t0=time.time(); R and time.sleep(.6)
    for c in (open(A[1]).read().splitlines() if T else A):
        if not c.strip() or c[0]=='#':
            if T: print(c)
            continue
        t=time.time(); do(c)
        if T: print(f'{t-t0:6.1f} {time.time()-t:5.1f}  {c}',flush=True)
    if rec: time.sleep(1); rec.send_signal(signal.SIGINT); rec.wait()
