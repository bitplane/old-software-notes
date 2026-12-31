import os,sys,time,shutil
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import drive
W=os.path.expanduser('~/work/cad-professional-atari-data')
def do(s):
    for c in s.split(): drive.do(c)
def fields(*v):
    for i,a in enumerate(v):
        if i: do('k:Down')
        do('k:Escape'); drive.typ(str(a))
TOP={'point':78,'line':100,'circle':189,'arc3':211,'ngon':255,'round':277,'rect':299,'all':364,'delete':496,'group':584,'pointer':628}
def tool(n,b=1,w=1.2): do(f'c:{TOP[n]},9,{b} w:{w}')
def dialog(n,*v): tool(n,3); do('w:1.3'); fields(*v); do('k:Return w:1.8')
def line(*v): dialog('line',*v)
def rect(*v): dialog('rect',*v)
def sel(): do('c:364,9 w:1.5')
def clear(): do('c:364,9 w:1.5 c:496,9 w:2')
def shot(n): do(f's:{n}')
def saveas(n):
    do(f'w:.3 c:11,263 w:3 c:415,320 w:.6 k:Escape'); drive.typ(n)
    do(f'w:.6 c:285,313 w:2.5 s:q-{n} k:Return')
    p=f'{W}/c/{n}.CAD'
    for i in range(40):
        time.sleep(.5)
        if os.path.exists(p): break
    do('w:1.5 c:85,355 w:2.5')
    if os.path.exists(p):
        time.sleep(.5); shutil.copy(p,f'{W}/out/{n}.CAD'); os.remove(p); print(n,os.path.getsize(f'{W}/out/{n}.CAD'),flush=True)
    else: print(n,'NOT SAVED',flush=True)
def boot():
    do('home w:1 k:Return w:9 s:boot1 c:464,185 w:1.5 c:465,187 w:2 s:boot2 c:168,335 w:13 s:boot3')
    do('c:185,113 w:4 c:415,320 w:1 k:Escape'); drive.typ('BASE'); do('w:.5 c:285,292 w:4 k:Return w:4 c:85,355 w:4 s:boot4')
def boot_to_fm(o='Quer',din=None):
    do('home w:1 k:Return w:9')
    if din: do(din+' w:1')
    do('c:464,185 w:1.5 c:465,187 w:2 s:sheet c:168,335 w:13 s:fm0 c:185,113 w:4')
def empty():
    do('w:.3 c:11,263 w:3.5 c:285,334 w:2 c:280,232 w:2.5')
def openf(n,first=False,presheet=None,ans=None):
    # file manager must be closed (first=False) or open (first=True, straight after boot_to_fm)
    shutil.copy(f'{W}/out/{n}.CAD',f'{W}/c/{n}.CAD')
    log=f'{W}/run/hatari.log'; at=os.path.getsize(log)
    if presheet:
        empty(); do('c:85,355 w:4'); presheet(); do('c:11,263 w:4')
    elif not first: empty()
    do('c:415,320 w:.8 k:Escape'); drive.typ(n); do(f'w:.8 c:285,292 w:4.5 s:fm-{n}')
    if ans: do(ans)
    do(f'c:85,355 w:4.5 s:v-{n} c:166,391 w:4 m:320,200 w:.6 s:o-{n}')
    t=open(log,'rb').read()[at:]
    ok=f'Fopen("C:\\{n}.CAD", read-only)'.encode() in t
    print(n,'opened' if ok else 'NO FOPEN',flush=True)
    os.remove(f'{W}/c/{n}.CAD')
def rdrag(x1,y1,x2,y2):
    drive.move(x1,y1); time.sleep(.4); drive.btn(3,1); time.sleep(.5); drive.move(x2,y2); time.sleep(.3); drive.btn(3,0); do('w:2.5')
def pick(x,y): do(f'c:628,9 w:1.2 c:{x},{y} w:1.8')
