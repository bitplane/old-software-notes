from vc import *
@doc
def dim_angular():
    dimtext(ANG,(338,313),(170,313)); dimdraw(ANG,(60,100),(140,100),(60,180),(100,140),(92,130)); shot("ang")
@doc
def dim_angular_cw():
    dimset(ANG,(357,96)); dimdraw(ANG,(60,100),(140,100),(60,180),(100,140),(92,130)); dimset(ANG,(357,80))
@doc
def dim_radius():
    draw("c",(90,130),(120,130)); dimtext(RAD,(358,201),(160,201)); click(*RAD,after=.6); click(*scr(120,130),after=1); shot("r1"); ein(); pt(140,160); shot("r2"); arrow(); unein()
@doc
def dim_diameter():
    draw("c",(90,130),(120,130)); dimset(RAD,(138,109)); click(*RAD,after=.6); click(*scr(120,130),after=1); ein(); pt(140,160); arrow(); unein(); dimset(RAD,(138,88))
@doc
def dim_datum():
    dimtext(DAT,(358,201),(160,201)); click(*DAT,after=.6); shot("u0"); ein()
    for i,(a,b) in enumerate(((40,100),(40,180),(160,100),(80,140),(80,180),(160,140))): pt(a,b); time.sleep(.5); shot(f"u{i+1}")
    arrow(); unein()
if __name__=="__main__": run()
