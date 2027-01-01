# verify.py: after a restart of the program, opens every drawing again, plots it and photographs it. Skips those in verify.log
import os,time
names=open(D+'/scripts/names.txt').read().split()
done={l.split()[1] for l in open(D+'/verify.log') if l.startswith('OK ')} if os.path.exists(D+'/verify.log') else set()
def log(*a): print(*a,file=open(D+'/verify.log','a'),flush=True)
def hl():
    """the highlighted name, looking only inside the list box: the drawing behind has yellow lines"""
    im=grab(); A=np.asarray(im).astype(int); y=(A[...,0]>200)&(A[...,1]>200)&(A[...,2]<120)
    for r in range(5,24):
        if y[r*8:r*8+8,49:143].mean()>.5: return grid(im)[r][6:18].strip(' ~')
    return ''
def pickfile(w):
    """moves through the file list one row at a time, waiting for each move to show"""
    d='Up'; stuck=0
    for i in range(400):
        s.still(); a=hl()
        if a==w:
            time.sleep(.3)
            if hl()==w: s.key('Return'); time.sleep(.5); return
        s.key(d); e=time.time()+1.5
        while time.time()<e and hl() in(a,''): time.sleep(.05)
        stuck=stuck+1 if hl()==a else 0
        if stuck>3: d='Down' if d=='Up' else 'Up'; stuck=0
    raise Problem(w+' is not in the list, at '+hl())
def load(n): s.k('Alt_L+f',.4); s.key('l'); s.still(); s.key('Return'); s.wait('elect drawing'); s.still(); pickfile(n+'.GVF'); s.still(20,.5)
def pic(n): s.cad('i','o'); time.sleep(.3); s.still(); grab().save(f'{D}/pics/{n}.png'); s.key('Escape'); s.still()
TURN='LINEZ RECTZ RECTTIP RECTCOPY BOX BOXTURN BOXPERSP PRISM FRUSTUM BALL TORUS NUMBERS'.split()
FILL='RECT RECTFILL RECTPAT RECTBG RECTZ ORDER1 ORDER2 BOX PRISM FRUSTUM BALL TORUS RECTOPEN CIRCLE ELLIPSE'.split()
if 'La=' in top(): s.cad('e'); s.still()
if 'Output' not in grid()[0]:
    s.dos(); s.type('PRCAD\n'); time.sleep(1.5); s.start()
for n in names:
    if n in done: continue
    t=time.time()
    if 'La=' in top(): s.cad('e'); s.still()
    for go in range(3):
        load(n); time.sleep(.5); s.still(20,.4)
        seen=[l for l in grid() if 'Drawing =' in l]
        if any(l.upper().rstrip('~ ').endswith(chr(92)+n+'.GVF') for l in seen): break
        log('RETRY',n,seen)
    else: raise Problem('wrong file for '+n+' '+str(seen))
    # plot
    if not os.path.exists(f'{D}/cc/PC3D/{n}.HPG'):
        s.k('Alt_L+o',.5); s.key('o'); s.wait('Port')
        for i in range(12):
            if '= File' in top(): break
            s.key('p'); time.sleep(.5)
        s.key('l'); s.wait('driver'); s.still(); s.key('Return'); s.wait('Name'); s.type(n+'\n'); s.wait('Port',t=60); s.still(); s.key('Escape'); s.still()
    s.edit(); s.still()
    head=top()
    pic(n)
    if n in FILL and n not in TURN: s.hide('q','t'); s.still(60,.8); pic(n+'-filled')
    if n in TURN:
        if n not in('BOXTURN',): s.rotate(*iso(30,25))
        if n!='BOXTURN': pic(n+'-turned')
        if n in FILL or n in('BOXTURN','BOXPERSP','RECTTIP','RECTCOPY'): s.hide('q','t'); s.still(60,.8); pic(n+'-filled')
    log('OK',n,round(time.time()-t),head.replace('~','').strip())
log('END')
