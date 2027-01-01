import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from d3d import *
R=((TX(0),TY(0)),(TX(20),TY(20)))
GREEN,WHITE,SOLIDLN,DASHLN=(96,517),(118,493),(91,380),(121,380)
def base(): new(); grid_on(); rect(*R)
def params(): menu((320,56),(320,110),(320,156),after=2.5)
def ok(): click(825,433,after=2)
def val(x_,y_,s):
    move(x_,y_); x("mousedown",1); nap(.4)
    for i in range(8): key("BackSpace")
    for i in range(8): key("Delete")
    text(s); key("Return"); x("mouseup",1); nap(.6)
S=lambda n,k='object': (save_obj("Work:ed",n,k), print(n,os.path.exists(W+"/work/ed/"+n),flush=True))
for step in sys.argv[1:]:
    if step=="exports":
        base(); S("rect.iff","screen"); S("rect-wire","wire"); view3d(); click(*SOLID,after=5); S("rect-solid","solid"); click(*DRS,after=1)
    if step=="green": new(); grid_on(); click(*GREEN,after=.6); rect(*R); S("rect-green"); click(*WHITE,after=.6)
    if step=="dash": new(); grid_on(); click(*DASHLN,after=.6); rect(*R); S("rect-dashed"); click(*SOLIDLN,after=.6)
    if step=="inch": params(); click(398,163,after=.6); ok(); base(); S("rect-inch"); params(); shot("pi","854x682+85+43"); click(291,163,after=.6); ok()
    if step=="scale": params(); val(345,261,"2"); shot("ps","854x682+85+43"); ok(); base(); S("rect-scale2"); params(); val(345,261,"1"); ok()
    if step=="lamp": params(); val(675,423,"7"); shot("pl","854x682+85+43"); ok(); base(); S("rect-lamp7"); params(); val(675,423,"1"); ok()
    if step=="two": base(); rect((TX(30),TY(0)),(TX(40),TY(10))); crop("two"); S("two-rects")
