# play.py NAME... : restart with play.dsk, load each animation and take pictures while it plays
import sys, os, time, subprocess, shutil
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, W+'/scr')
import d
from specs import *
def menu():
    time.sleep(3); until(lambda: (lambda h: bool(h) and h[1] < 130 and 290 < h[0] < 430)(hl()), 'first menu'); shot('play-menu'); print('menu', hl(), flush=True)
shutil.copy(W+'/play.dsk', W+'/prog.dsk')
subprocess.run(['bash', W+'/scr/boot.sh'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); d.warped = False; d.focus()
sel(392); ent(1); load(); stable(2); shot('play-panel'); time.sleep(3); ent(1); time.sleep(1); k('Left'); shot('play-same'); ent(1); load(); menu()
for n in sys.argv[1:]:
    sel(408); ent(1); load(); shot('play-box'); ent(.8); line(n, 1); shot('play-name'); ent(1); warp(True); time.sleep(4); warp(False); load(); time.sleep(3)
    shot('play-%s-a' % n); time.sleep(.7); shot('play-%s-b' % n)
    tap('space', .2); time.sleep(1); shot('play-%s' % n); tap('space', .2); time.sleep(1)
    ent(1); time.sleep(1); k('Left'); shot('play-end'); ent(1); load(); menu()
    print(n, flush=True)
