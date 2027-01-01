import sys,glob; sys.path.insert(0,__file__.rsplit('/',1)[0])
from drv import *
names=sorted(os.path.basename(p)[:-5] for p in glob.glob(OUT+'/*.slvs'))
if sys.argv[1:]: names=sys.argv[1:]
three=lambda n: n.startswith(('3d-extrude','3d-two','3d-lathe','3d-line','asm-solid'))
EX={'everything-flat':[(125,'.png'),(142,'.pdf'),(142,'.eps'),(142,'.svg'),(142,'.step'),(142,'.plt'),(142,'.txt')],
    '3d-extrude-with-hole':[(193,'.stl'),(193,'.obj'),(210,'.step'),(176,'-wire.dxf')],
    '3d-two-extrudes-difference':[(193,'.stl'),(210,'.step'),(176,'-wire.step')],
    '3d-lathe-torus':[(193,'.stl'),(210,'.step')], '3d-extrude-rect-mesh':[(193,'.stl')],
    'asm-solid-once':[(193,'.stl')], '3d-extrude-text':[(193,'.stl')]}
start(); bad=[]
for n in names:
    t0=time.time()
    openf(n)
    if n.startswith(('many','asm')): w(2)
    for _ in range(20):
        if any(x.endswith(n+'.slvs') for x in title()): break
        w(.5)
    else: bad.append(n); print('NOT OPENED',n,names_() if False else title(),flush=True); key('Escape'); continue
    ng=open(OUT+'/'+n+'.slvs','rb').read().count(b'AddGroup')
    if three(n):
        click(80,11,after=.8); click(140,125,after=2.5); key('f',after=2); move(400,370); xd('click',5); w(1)
    elif n!='line-dist-huge':
        click(831,12,after=.6); click(969,161+20*ng,after=.8)
        click(974,130,after=.6); typ('5'); key('Return',after=.8)
        click(1048,192,after=.6); typ('0, 0, 0'); key('Return',after=.8)
        click(831,12,after=.6)
    move(600,720); w(.8); shot('r-'+n,'790x730+0+0')
    for y,ext in EX.get(n,[]): export(y,n+ext)
    print('opened',n,round(time.time()-t0,1),flush=True)
print('DONE',len(names),'bad',bad)
stop()
