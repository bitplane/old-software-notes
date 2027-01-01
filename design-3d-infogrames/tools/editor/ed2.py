import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from d3d import *
exec(open(W+"/ed.py").read().split("for step in")[0].split("from d3d import *")[1])
E=W+"/work/ed/"
def made(n,size,draw):
    for t in range(3):
        new(); grid_on(); draw()
        if os.path.exists(E+n): os.rename(E+n,W+f"/work/scrap/{n}-{int(time.time())}")
        save_obj("Work:ed",n)
        got=os.path.getsize(E+n) if os.path.exists(E+n) else 0
        print(n,got,flush=True)
        if got==size: return True
    return False
R=((TX(0),TY(0)),(TX(20),TY(20)))
sq=lambda: rect(*R)
click(307,210,after=1.5); move(690,327); x("mousedown",1); nap(.3); key("Return"); x("mouseup",1); nap(2); click(*CONFIRM,after=3)
print("vso",os.path.exists(E+"rect.vso"),flush=True); click(*DRS,after=1.5)
def dashed(): click(*DASHLN,after=.8); crop("d1"); sq()
made("rect-dashed",299,dashed); crop("d2"); click(*SOLIDLN,after=.6)
def poly():
    click(*POLY,after=.8)
    for p in ((0,0),(30,0),(30,20),(30,20),(0,0)): click(TX(p[0]),TY(p[1]),after=.9)
    crop("po0"); click(383,230,after=1.5); click(*DRS,after=1.5); crop("po1")
made("poly3",263,poly)
def two(): sq(); rect((TX(30),TY(0)),(TX(40),TY(10))); click(*DRS,after=1); crop("two")
made("two-rects",462,two)
