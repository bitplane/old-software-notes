#!/usr/bin/python3
"""ui.py - on EMU_HOST: mouse and keys for the hidden display. Commands, one per argument:
  c X Y | dc X Y | r X Y (right) | m X Y | drag X Y X2 Y2 | k KEY | t TEXT | s SECONDS | shot NAME [WxH+X+Y] | win"""
import os,subprocess as S,sys,time
os.environ['DISPLAY']=':521'
D=os.path.expanduser('~/work/cadstd-lite')
def x(*a): S.run(['xdotool',*map(str,a)],check=True)
PACE='PACE' in os.environ                              # with PACE=1, about the speed of a person
P=[640,480]
def move(X,Y):
    X=int(X); Y=int(Y)
    if PACE:
        n=max(1,int(18*min(1,(abs(X-P[0])+abs(Y-P[1]))/400)))
        for i in range(1,n): f=(1-__import__('math').cos(3.14159*i/n))/2; x('mousemove',round(P[0]+(X-P[0])*f),round(P[1]+(Y-P[1])*f)); time.sleep(.03)
    P[:]=X,Y; x('mousemove',X,Y); time.sleep(.06)
def yes():                                           # answers the question about writing over a file
    if S.run(['xdotool','search','--onlyvisible','--name','Warning'],capture_output=True).stdout: do('k y'); time.sleep(.6)
def do(cmd):
    if cmd.startswith('#'): return
    w=cmd.split(' ',1); op=w[0]; rest=w[1] if len(w)>1 else ''; a=rest.split()
    if op in('c','r','dc'):
        move(int(a[0])-1,a[1]); move(a[0],a[1]); b=3 if op=='r' else 1
        for _ in range(2 if op=='dc' else 1): x('mousedown',b); time.sleep(.05); x('mouseup',b); time.sleep(.05)
        time.sleep(.6 if PACE else .2)
    elif op=='m': move(int(a[0])-1,a[1]); move(a[0],a[1])
    elif op=='drag':
        move(a[0],a[1]); x('mousedown',1); time.sleep(.1)
        for i in range(1,11): move(int(a[0])+(int(a[2])-int(a[0]))*i//10,int(a[1])+(int(a[3])-int(a[1]))*i//10)
        x('mouseup',1); time.sleep(.2)
    elif op=='k':
        for k in a: x('key','--delay',30,k); time.sleep(.4 if PACE else .12)
    elif op=='t': x('type','--delay',130 if PACE else 25,'--',rest); time.sleep(.4 if PACE else .15)
    elif op=='xy':                                   # a place, typed in the X and Y boxes
        for i in range(0,len(a),2):
            do('dc 60 717'); do('t '+a[i]); do('k Return'); do('t '+a[i+1]); do('k Return'); time.sleep(.1)
    elif op=='end': do('m 402 92'); do('r 400 90')          # right button in an empty place
    elif op=='all': do('c 121 37'); do('s .4'); do('c 124 57'); do('s .4')
    elif op=='clear':                                # ends any tool; the Text tool comes back with its window on Escape
        do('k Escape'); time.sleep(.5)
        if S.run(['xdotool','search','--onlyvisible','--name','Enter Text'],capture_output=True).stdout: do('c 690 439'); time.sleep(.5)
    elif op=='new':                                  # a new drawing with the saved settings
        for go in range(3):
            do('clear'); do('k alt+f n'); time.sleep(.9)
            if S.run(['xdotool','search','--onlyvisible','--name','Confirm'],capture_output=True).stdout: do('k n'); time.sleep(.9)      # don't save the changes
            if S.run(['xdotool','search','--onlyvisible','--name','Startup Wizard'],capture_output=True).stdout:
                for c in('c 290 405','s .3','c 745 577','s .8'): do(c)
                return
        print('NO NEW DRAWING')
    elif op=='save':
        f=f'{D}/prefix/drive_c/n/{a[0]}.cad'; t0=time.time()
        for go in range(3):
            for c in('clear','k alt+f a','s .8','t C:\\n\\'+a[0]+'.cad','k Return','s .8'): do(c)
            yes()
            if os.path.exists(f) and os.path.getmtime(f)>t0-2: return
        print('NOT SAVED',a[0])
    elif op=='open':
        do('clear'); do('k alt+f o'); time.sleep(.9)
        if S.run(['xdotool','search','--onlyvisible','--name','Confirm'],capture_output=True).stdout: do('k n'); time.sleep(.9)
        for c in('t '+rest,'k Return','s .9'): do(c)
    elif op=='export':                               # export NAME EXT, with the type's button at its place
        X=dict(dxf=287,hpg=365,pdf=443,ps=521,svg=599,dae=677)[a[1]]
        for c in('clear','k alt+f e','s .8',f'c {X} 266','s .2','c 440 549','s .9','t C:\\n\\'+a[0]+'.'+a[1],'k Return','s .8'): do(c)
        yes(); time.sleep(1.8)
    elif op=='lt': do('c 183 57'); time.sleep(.3); do(f'c 120 {76+15*int(a[0])}')      # line type 0 to 10
    elif op=='abs':                                  # ticks Abs if it is not
        from PIL import Image
        S.run(['import','-window','root','-crop','9x9+229+712','+repage',D+'/shots/abs.png'])
        if sum(1 for p in Image.open(D+'/shots/abs.png').convert('L').getdata() if p<90)<6: do('c 233 716'); do('s .3')
    elif op=='layer':                                # twice, as the first click is sometimes lost
        for _ in 0,1: do('s .4'); do(f'c {850+20*(int(a[0])%8)} {380+20*(int(a[0])//8)}')
    elif op=='dimset':                               # text style 0-2, accuracy 0-5, arrow 0-3, leader arrow 0-2
        t,n,ar,le=map(int,a)
        for c in('c 229 37','c 260 58','s .6','c 693 259','s .3',f'c 480 {278+13*t}','s .3','c 677 313','s .3',f'c 649 {332+13*n}','s .3',f'c {(357,446,528,609)[ar]} 432',f'c {(401,490,580)[le]} 494','c 458 568','s .5'): do(c)
    elif op=='text':                                 # size 1-5, x, y, angle, words
        sz,X,Y,A,words=rest.split(' ',4)
        for c in('k alt+d t','s .6','c 809 395','s .3',f'c 600 {399+13*int(sz)}','s .3','dc 500 358','t '+words,'k Return','s .5',f'xy {X} {Y}','s .2','dc 460 717','t '+A,'k Return','s .3','end','s .2'): do(c)
    elif op=='w':                                    # clicks places given in mm, when the whole A4 sheet is shown
        for i in range(0,len(a),2): do(f'c {round(33.5+2.513*float(a[i]))} {round(642.3-2.513*float(a[i+1]))}')
    elif op=='wm': do(f'm {round(33.5+2.513*float(a[0]))} {round(642.3-2.513*float(a[1]))}')
    elif op=='tool':                                 # an edit button by name
        N='copy move delete entity rotate mirrorx mirrory scale array polar text texttype linetype layer simplify join'.split(); i=N.index(a[0]); do(f'c {848+24*(i%7)} {201+24*(i//7)}')
    elif op=='box':                                  # drags a box given in mm, when the whole A4 sheet is shown
        q=[round(33.5+2.513*float(v)) if i%2==0 else round(642.3-2.513*float(v)) for i,v in enumerate(a)]; do('drag %d %d %d %d'%tuple(q))
    elif op=='none': do('c 172 37'); do('c 175 57')          # Unselect, All
    elif op=='ang': do('dc 460 717'); do('t '+rest); do('k Return'); time.sleep(.2)
    elif op=='s': time.sleep(float(rest))
    elif op=='shot':
        c=['import','-window','root']+(['-crop',a[1],'+repage'] if len(a)>1 else [])+['-colors','64',f'{D}/shots/{a[0]}.png']; S.run(c)
    elif op=='win': print(S.run("for i in $(xdotool search --onlyvisible --name '.*' 2>/dev/null); do echo $i $(xdotool getwindowname $i) $(xdotool getwindowgeometry --shell $i|tr '\\n' ' '); done",shell=True,capture_output=True,text=True).stdout)
    else: raise SystemExit('what is '+cmd)
if __name__=='__main__':
    if sys.argv[1]=='-f':                                # -f FILE: one command a line, with the time each took
        t0=time.time()
        for c in open(sys.argv[2]).read().splitlines():
            t=time.time(); do(c); print(f'{t-t0:6.1f} {time.time()-t:5.1f}  {c}')
    else:
        for c in sys.argv[1:]: do(c)
