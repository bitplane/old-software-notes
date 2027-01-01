import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from d3d import *
click(628,576,after=1); key("Return"); nap(6); click(*DRS,after=1)
for n,kind in [("rect","object"),("rect-green","object"),("rect-dashed","object"),("two-rects","object"),("text","object"),("polyedge","object"),("ellzero","object"),("empty","object"),("rect.part","part"),("rect.vso","vso")]:
    new(); menu(*load(kind),after=2)
    if kind=="vso": click(273,185,after=1.5); click(307,210,after=1)
    field(DRAWER,"Work:ed",18); field(FILE,n,14); shot("req-"+n,"400x34+300+348"); click(*CONFIRM,after=3)
    if n!="text": zoom(652)
    view3d(); click(*SOLID,after=4); picture(f"{W}/pics/ed-{n}.png"); print(n,flush=True); click(*DRS,after=1.5)
