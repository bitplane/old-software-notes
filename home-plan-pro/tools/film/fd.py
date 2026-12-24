#!/usr/bin/python3
"""fd.py - on the emulator machine: drives Home Plan Pro 5 in a 960x540 window on display :251.
Arguments are commands; -f FILE reads them from a file, one a line, and prints the time of each. PACE=1 moves like a person. REC=NAME records.
c dc r m X Y | k KEYS | t TEXT | s SEC | shot NAME [geom] | win | view X Y DOTS | w wm wr wd X Y .. | tool NAME | menu NAME Y | num X Y N"""
import os,subprocess as S,sys,time,math,json
os.environ['DISPLAY']=':251'
D=os.path.expanduser('~/tmp/home-plan-pro-film'); PACE='PACE' in os.environ
TOOL={n:(20+34*(i%2),98+28*(i//2)) for i,n in enumerate('select group line dim poly rect arc circle wall pattern door window text fast fill figs hide clone picture bezier parallel double'.split())}
MENU=dict(file=15,edit=46,options=88,view=131,prefs=185,tools=246,auto=297,layers=352,pictures=402,text=447,window=491)
V=[112,130,1.0]     # where the plan's 0,0 is on the screen, and dots per inch
P=[480,300]
def x(*a): S.run(['xdotool',*map(str,a)],check=True)
def move(X,Y):
    X=int(X); Y=int(Y); d=math.dist(P,(X,Y))
    if PACE and d>3:
        n=max(2,int(6+d/28)); 
        for i in range(1,n): f=(1-math.cos(math.pi*i/n))/2; x('mousemove',round(P[0]+(X-P[0])*f),round(P[1]+(Y-P[1])*f)); time.sleep(.016)
    P[:]=X,Y; x('mousemove',X,Y); time.sleep(.08)
def do(cmd):
    global V
    op,_,rest=cmd.partition(' '); a=rest.split()
    if op in('c','r','dc'):
        move(*a); b=3 if op=='r' else 1
        for _ in range(2 if op=='dc' else 1): x('mousedown',b); time.sleep(.06); x('mouseup',b); time.sleep(.06)
        time.sleep(.45 if PACE else .2)
    elif op=='m': move(*a)
    elif op in('p','pp'): do(('c' if op=='p' else 'dc')+f' {int(a[0])-160} {int(a[1])-90}')      # a click in a window that the program centres
    elif op=='k':
        for k in a: x('key','--delay',30,k); time.sleep(.35 if PACE else .12)
    elif op=='t': x('type','--delay',120 if PACE else 25,'--',rest); time.sleep(.35 if PACE else .15)
    elif op=='s': time.sleep(float(rest))
    elif op=='shot' and os.environ.get('REC'): print(f'#mark {a[0]}',flush=True)
    elif op=='shot': S.run(['import','-window','root','-crop',a[1] if len(a)>1 else '960x540+0+0','+repage','-colors','128',f'{D}/shots/{a[0]}.png'])
    elif op=='win': print(S.run("for i in $(xdotool search --onlyvisible --name '.*' 2>/dev/null); do echo $(xdotool getwindowname $i); done",shell=True,capture_output=True,text=True).stdout)
    elif op=='view': V=[float(v) for v in a]
    elif op in('w','wm','wr','wd'):      # places in inches on the plan: click, only move, right click, double click
        for i in range(0,len(a),2): do({'w':'c','wm':'m','wr':'r','wd':'dc'}[op]+f' {round(V[0]+V[2]*float(a[i]))} {round(V[1]+V[2]*float(a[i+1]))}')
    elif op=='fig':       # fig PAGE ROW COL: takes a ready-made figure (page: button's y, or w1 w2 doors)
        do('tool figs'); time.sleep(.7); g,r,c=a; wd=dict(w1=95,w2=125,doors=302)
        if g in wd: do('c 465 60'); time.sleep(.3); do(f'c 215 {wd[g]}')
        else: do('c 210 %d'%dict(furn=95,kit=124,cab=153,bath=182,yard=269)[g])
        time.sleep(.4); do(f'c {299+90*int(c)} {130+100*int(r)}'); time.sleep(.4)
    elif op=='turn':      # right clicks on the empty right side of the plan would move the figure, so on the spot
        for _ in range(int(a[0])): x('mousedown',3); time.sleep(.06); x('mouseup',3); time.sleep(.3)
    elif op=='tool': do('c %d %d'%TOOL[a[0]])
    elif op=='menu': do(f'c {MENU[a[0]]} 37'); time.sleep(.3); a[1:] and do(f'c {MENU[a[0]]+45} {int(a[1])-8*(a[0]=="file")}')      # menu NAME Y (the File menu is too tall and slides up 8)
    elif op=='num': do(f'c {a[0]} {a[1]}'); do('k End'); do('k shift+Home'); do('t '+a[2])      # a number field
    else: raise SystemExit('what is '+cmd)
if __name__=='__main__':
    A=sys.argv[1:]; T=A[0]=='-f'; R=os.environ.get('REC'); rec=None
    if R:       # records the window into rec/R.mkv; times in the log then count from its first picture
        os.makedirs(D+'/rec',exist_ok=True); L=f'{D}/rec/{R}.log'; rec=S.Popen(['ffmpeg','-y','-loglevel','info','-thread_queue_size','512','-f','x11grab','-framerate','30','-video_size','960x540','-draw_mouse','1','-i',':251+0,0','-c:v','libx264','-preset','ultrafast','-threads','4','-crf','4','-pix_fmt','yuv444p',f'{D}/rec/{R}.mkv'],stdin=S.DEVNULL,stderr=open(L,'w'))
        t=time.time()
        while time.time()-t<10 and 'Output #0' not in open(L).read(): time.sleep(.02)
    t0=time.time(); R and time.sleep(.6)
    for c in (open(A[1]).read().splitlines() if T else A):
        if not c.strip() or c[0]=='#': 
            if T: print(c)
            continue
        t=time.time(); do(c)
        if T: print(f'{t-t0:6.1f} {time.time()-t:5.1f}  {c}',flush=True)
    if rec: import signal; time.sleep(1); rec.send_signal(signal.SIGINT); rec.wait()
