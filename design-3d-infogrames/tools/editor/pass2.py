# pass2.py NAME... : like pass.py, but checks that the rotate click took (axis marker equals that of sqbase)
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from d3d import *
AX="60x60+530+400"; ref=None
NOZOOM={"numbers","hub10","hub11","wedgecnv","one2obj","two1obj"}
def load_file(n):
    new(); menu(*load('object'),after=1.8); field(DRAWER,"Work:",18); field(FILE,n,14)
    shot("req-"+n,"400x34+300+348"); click(*CONFIRM,after=2.5)
def view(n):
    for t in range(4):
        flat=grab(AX); view3d(); move(890,56,.5); now=grab(AX)
        if ref is None and now!=flat: return now
        if ref is not None and now==ref: return now
        print(n,"rotate retry",t); 
        if now!=flat: load_file(n); 
        if n not in NOZOOM: zoom(652)
    raise SystemExit("no rotation "+n)
for n in sys.argv[1:]:
    load_file(n)
    if n!="sqbase":
        if os.path.exists(f"{W}/work/re/{n}"): os.rename(f"{W}/work/re/{n}",f"{W}/work/re/{n}.old-{int(time.time())}")
        save_obj("Work:re",n)
    if n not in NOZOOM: zoom(652)
    if n in ("one2obj","two1obj"):
        for i in range(int(os.environ.get("PAN","3"))): click(285,712,after=.8)
    r=view(n); ref=r if ref is None else ref
    picture(f"{W}/shots/wire-{n}.png"); click(*SOLID,after=5); picture(f"{W}/pics/{n}.png")
    print(n,"ok",os.path.exists(f"{W}/work/re/{n}"),flush=True); click(*DRS,after=1)
