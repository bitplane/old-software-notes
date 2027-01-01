# pass.py NAME... : clear, load Work:NAME, save it back to Work:re/NAME, picture with a solid render.
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from d3d import *
WIDE={"numbers","hub10","hub11"}; MID={"one2obj","two1obj"}; NOZOOM=WIDE|{"wedgecnv"}
os.makedirs(W+"/pics",exist_ok=True)
for n in sys.argv[1:]:
    t=time.time(); new(); empty=panes()
    menu(*load('object'),after=1.8); field(DRAWER,"Work:",18); field(FILE,n,14)
    shot("req-"+n,"400x34+300+348"); click(*CONFIRM,after=2.5); after=panes()
    if os.path.exists(f"{W}/work/re/{n}"): os.rename(f"{W}/work/re/{n}",f"{W}/work/re/{n}.old-{int(t)}")
    save_obj("Work:re",n)
    ok=os.path.exists(f"{W}/work/re/{n}")
    if n not in NOZOOM: zoom(646 if n in MID else 652)
    view3d(); click(*SOLID,after=3.5); picture(f"{W}/pics/{n}.png")
    print(n,"empty",empty,"loaded",after,"resaved",ok,"s",int(time.time()-t),flush=True)
    click(*DRS,after=1)
    if not ok: sys.exit("no resave: stop")
