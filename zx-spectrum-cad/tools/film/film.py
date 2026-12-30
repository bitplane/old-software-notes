"""python3 -I film.py NAME [until]  -- the whole kennel, one take, pictures kept per key press."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from drv import *
import numpy as np
NAME=sys.argv[1]; R=None
A=(40,20,40); B=(140,20,40); C=(140,20,160); Dd=(40,20,160); E=(40,80,40); F=(140,80,40); G=(140,80,160); H=(40,80,160)
P=(90,120,40); Q=(90,120,160); I=(70,20,40); J=(70,55,40); K=(90,70,40); L=(110,55,40); M=(110,20,40)
LAB={'8':'8','7':'7','6':'6','Right':'CS+8','Up':'CS+7','Down':'CS+6','Return':'ENTER','Shift_L+0':'CS+0','Shift_L+z':'CS+Z'}
def lab(k): return LAB.get(k,k.upper())
def cur():
    "cursor as (right, up, deep), read off the column"
    t=text()
    try: return tuple(int(t[r][26:].strip(' ~')) for r in (6,8,7))
    except ValueError: return None
def do(k,q=0.3,most=4.0,hold=0.12,label=None):
    R.step(label or lab(k),k,q=q,most=most,hold=hold)
def rest(t=0.5): R.step(None,None,q=t,most=t+1)
AX=(('8','Right'),('7','Up'),('6','Down'))
def step(ax,sg):
    "one tap: held only till the readout changes, so it is exactly one step"
    k=AX[ax][0 if sg>0 else 1]; before=cur(); fr=[(0,R.put(grab()))]; t0=time.time()
    xdo('keydown',k)
    while time.time()-t0<1.2:
        im=grab(); n=R.put(im)
        if n!=fr[-1][1]:
            fr.append((time.time()-t0,n))
            if cur() not in (before,None): break
        time.sleep(0.004)
    xdo('keyup',k)
    last=time.time()
    while time.time()-last<0.07 and time.time()-t0<2:
        n=R.put(grab())
        if n!=fr[-1][1]: fr.append((time.time()-t0,n)); last=time.time()
    R.lines[-1]['steps'].append(dict(label=lab(k),frames=fr,busy=round(fr[-1][0],3)))
def mv(tgt):
    "walk to tgt, the three axes taken turn about so that a slope goes as a slope"
    time.sleep(0.05); c=cur()
    n=[(tgt[i]-c[i])//5 for i in range(3)]; tot=max(map(abs,n)) or 1; done=[0,0,0]
    for s in range(1,tot+1):
        for i in range(3):
            want=round(abs(n[i])*s/tot)
            while done[i]<want: step(i,1 if n[i]>0 else -1); done[i]+=1
    time.sleep(0.25)
    for again in range(6):
        c=cur()
        if c==tgt: return
        print('put right',tgt,c,flush=True)
        for i in range(3):
            for k in range(abs(tgt[i]-c[i])//5): step(i,1 if tgt[i]>c[i] else -1)
        time.sleep(0.4)
    raise SystemExit('mv %s: at %s\n%s'%(tgt,cur(),screen()))
def pt(t): mv(t); do('p',q=0.35)
def pen(): do('o',q=0.35)
def line(i):
    R.line(i)
    if len(sys.argv)>2 and i==sys.argv[2]: raise SystemExit('stop at '+i)
def cross():
    "where the two long lines of the crosshair cross, in window pixels"
    a=np.asarray(grab(),dtype=np.int16).sum(2)>200
    x=int(a[24:216,32:228].sum(0).argmax())+32; y=int(a[24:216,32:228].sum(1).argmax())+24
    return x,y
def film():
    line('s01'); line('s02'); line('s03')
    line('s04'); rest(2.0); do('Shift_L+0',q=1.0,hold=0.2)
    line('s05'); rest(1.0)
    for i in range(2): step(0,1)
    for i in range(2): step(0,-1)
    line('s06')
    for ax in (0,1,2):
        for sg in (1,1,1,-1,-1,-1): step(ax,sg)
        rest(0.3)
    line('s07'); rest(1.0); mv(A)
    line('s08'); do('p',q=0.6); mv(B); do('p',q=0.4)
    line('s09'); pt(F)
    line('s10'); pt(P); pt(E); pt(A)
    line('s11'); rest(0.3); pen()
    line('s12'); do('p',q=0.3); pt(Dd)
    line('s13'); pt(H); pt(Q); pt(G); pt(C); pt(Dd); pen()
    line('s13b'); pt(C); pt(B); pen()
    line('s14'); pt(E); pt(H); pen(); pt(F); pt(G); pen(); pt(P); pt(Q); pen()
    line('s15'); pt(I); pt(J); pt(K); pt(L); pt(M); pen()
    line('s16'); do('3',q=1.0); rest(2.5); do('1',q=1.0)
    line('s17'); rest(3)
    line('s18'); rest(3)
    line('s19'); do('k',q=1.0,hold=0.2)
    marks=(2,3,4,6,7,8,11,12,13)
    for i in range(15):
        if i==6: line('s20')
        do('j' if i in marks else 'Return',q=0.4,hold=0.15)
    line('s21'); do('h',q=0.6)
    rest(1.0)
    for i in range(4): step(1,1); rest(0.7)
    line('s22'); rest(2.0); do('h',q=0.6)
    line('s23')
    for x in (55,125):
        pt((x,20,40)); pt((x,10,40)); pt((x,10,160)); pt((x,20,160)); pen()
    line('s24'); rest(1.0); do('4',q=1.0)
    line('s25'); do('l',q=0.8)
    for n in range(60):
        x,y=cross(); dx,dy=132-x,112-y
        if abs(dx)<=3 and abs(dy)<=3: break
        if abs(dx)>3: do('8' if dx>0 else 'Right',q=0.08,hold=0.05)
        if abs(dy)>3: do('7' if dy<0 else 'Up',q=0.08,hold=0.05)
    print('crosshair at',cross(),flush=True)
    rest(0.5); do('p',q=1.0); rest(1.0); do('l',q=0.8); rest(0.6); do('l',q=1.0)
    line('s26'); rest(2.0)
    if cur()!=(90,90,40): print('WARNING crosshair landed at',cur(),flush=True)
    line('s27'); do('w',q=1.5,most=8); rest(1.5)
    for i in range(3): do('w',q=0.6,most=8)
    line('s28'); do('2',q=1.0); rest(1.0)
    line('s29'); do('b',q=0.6)
    for i in range(4): do('n',q=0.35,most=8)
    do('1',q=1.2,most=8)
    line('s30')
    for i in range(4): do('n',q=0.35,most=8)
    do('1',q=1.2,most=8); do('b',q=0.8)
    line('s31'); do('3',q=1.0)
    for i in range(8): do('x',q=0.25)
    do('3',q=1.0)
    for i in range(6): do('c',q=0.25)
    do('3',q=1.0)
    clear_tape()
    line('s32'); do('Shift_L+z',q=1.0,hold=0.2); rest(1.5); do('s',q=0.4); do('Return',q=0.6)
    for ch in 'kennel': do(ch,q=0.15,hold=0.08)
    do('Return',q=0.8)
    line('s33'); rest(3.0); do('k',q=0.4); rest(3.0); do('Return',q=1.0)
    line('s34'); rest(1.0); do('a',q=2.0,most=12,label='A'); rest(2)
    print('after save:\n'+screen(),flush=True)
    write_tape('kennel.tzx')
    # off camera: the machine is restarted with the program tape and, after it, the drawing as just saved
    t=open(W+'/kennel.tzx','rb').read()
    if len(t)<100: raise SystemExit('nothing saved: %d bytes'%len(t))
    open(W+'/both.tzx','wb').write(open(W+'/prog.tzx','rb').read()+t[10:])
    quit_fuse(); fuse(W+'/both.tzx'); load_program()
    R.last=None
    line('s35'); rest(3.0)
    line('s36'); do('Shift_L+z',q=1.0,hold=0.2); do('l',q=0.4); do('Return',q=0.6)
    for ch in 'kennel': do(ch,q=0.15,hold=0.08)
    do('Return',q=0.8); do('k',q=0.4); do('Return',q=1.0); do('a',q=2.5,most=12,label='A')
    print('after load:\n'+screen(),flush=True)
    line('s37'); do('c',q=0.4); do('Return',q=1.0); rest(1.5); do('3',q=1.5); rest(2)
    line('s38'); rest(2)
start()
try:
    load_program(); R=Rec(NAME); film()
finally:
    if R:
        R.save(); grab().resize((640,480),0).save(W+'/shots/%s-end.png'%NAME)
    stop()
