# ani.py NAME... : each animation from a fresh copy of ani-master.dsk (computing damages the program disk)
import sys, os, time, subprocess, shutil
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, W+'/scr')
import d
from specs import *
# name: object, axis, sign, angle steps down from 360, pictures, perspective conic?, hidden visible?
A = {'ANZ4':('CORNER','z','+',0,4,0,0), 'ANZ8':('CORNER','z','+',0,8,0,0), 'ANZ90':('CORNER','z','+',3,4,0,0),
     'ANX4':('CORNER','x','+',0,4,0,0), 'ANZNEG':('CORNER','z','-',0,4,0,0), 'ANCON':('CORNER','z','+',0,4,1,0),
     'ANTHID':('TETRA','z','+',0,4,0,0), 'ANTVIS':('TETRA','z','+',0,4,0,1)}
def boot():
    subprocess.run(['bash', W+'/scr/boot.sh'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); d.warped = False; d.focus()
def run(n):
    obj, ax, sign, ang, count, con, vis = A[n]
    shutil.copy(W+'/ani-master.dsk', W+'/prog.dsk'); boot()
    y0 = hl()[0]; sel(y0+32); ent(1); load(); ent(.8); line(obj, 1); ent(1); load(); until(is_obj, 'menu after load')
    sel(377); ent(1); load(); stable(2); shot(n+'-axes')
    if ax != 'z':
        k('Down') if False else None
        # Oz starts at +: clear it, go to the wanted axis, set the sign
        k('Up' if False else 'Down'); shot(n+'-axes2')
        for i in range(2-'xyz'.index(ax)): k('Left')
        k('Up' if sign == '+' else 'Down')
    elif sign == '-':
        k('Down'); k('Down')
    shot(n+'-axes3'); ent(1); stable(1)
    for i in range(ang): k('Down')
    shot(n+'-angle'); ent(1); stable(1)
    for i in range(15-count): tap('Down'); time.sleep(.4)
    stable(1); shot(n+'-count'); ent(1); load(); stable(1)
    if con or vis:
        shot(n+'-box0')
        if con: k('Up', 'Up'); k('Right'); k('Down', 'Down')
        if vis: k('Up'); k('Left'); k('Down')
    shot(n+'-box'); ent(1)
    tap('F9', .3, .5); stable(8, 600, 1.5, 8); tap('F9', .3, .5); time.sleep(8); stable(1); shot(n+'-filebox')
    ent(1); load(); stable(2); shot(n+'-after')
    time.sleep(3)
    subprocess.run(['python3','-I',W+'/kit/cpcdsk.py',W+'/prog.dsk','get',W+'/out/ani-'+n], stdout=subprocess.DEVNULL)
    f = W+'/out/ani-%s/%s.ANI' % (n, obj)
    shutil.copy(f, W+'/out/%s.ANI' % n)
    print('ani', n, os.path.getsize(f), flush=True)
for n in sys.argv[1:]:
    for go in (1, 2):
        try: run(n); break
        except (SystemExit, Exception) as e: print('FAIL', n, repr(e), flush=True); shot('fail-%s-%d' % (n, go))
print('end', flush=True)
