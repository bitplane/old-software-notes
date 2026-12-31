from vc import *
def ic(i): return (65+24*i,349)
def two(): line((40,160),(100,160)); line((120,140),(120,90))
Q1,Q2=scr(90,160),scr(120,130)
@doc
def trim(): 
    line((40,130),(140,130)); line((90,100),(90,160)); click(*ic(0),after=.7); shot("n1"); click(*scr(60,130),after=.8); click(*scr(90,150),after=1.2); shot("n2")
@doc
def fillet10():
    two(); dbl(*ic(2),1.6); shot("n3"); t(10); time.sleep(.3); shot("n4"); key("Return",1); click(*Q1,after=.8); click(*Q2,after=1.4)
@doc
def chamfer10():
    two(); dbl(*ic(3),1.6); shot("n5"); key("Tab",.3); t(10); time.sleep(.3); shot("n6"); key("Return",1); click(*Q1,after=.8); click(*Q2,after=1.4)
@doc
def line_broken():
    base(); click(*ic(1),after=.7); a,b=scr(80,140),scr(100,120); click(*a,after=.8); click(*b,after=1.2); shot("n7")
@doc
def perpendicular(): base(); click(*ic(4),after=.7); click(*scr(90,130),after=.8); pts((70,150),(70,100))
@doc
def parallel(): base(); click(*ic(5),after=.7); click(*scr(90,130),after=.8); shot("n8"); pts((60,150),(120,190))
@doc
def tangent(): draw("c",(90,130),(120,130)); click(*ic(6),after=.7); click(*scr(90,160),after=1); shot("n9"); pts((160,170)); shot("n10")
if __name__=="__main__":
    if "KON" in sys.argv: sys.argv.remove("KON"); new(); mac.drag((120,446),(150,330)); time.sleep(.6); shot("kon")
    run()
