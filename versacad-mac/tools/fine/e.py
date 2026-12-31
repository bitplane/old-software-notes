from vc import *
def rect(): draw("b",(40,100),(100,130))
def sel(p=(70,100)): click(*scr(*p),after=.7)
@doc
def rect_small(): rect()
@doc
def rect_moved(): rect(); sel(); key("shift+m",.8); shot("m1"); pts((80,150))
@doc
def rect_rot90left(): rect(); sel(); cmd("e",1.5)
@doc
def rect_rot90right(): rect(); sel(); cmd("r",1.5)
@doc
def rect_rotated(): rect(); sel(); key("shift+r",.8); shot("m2"); pts((140,160))
@doc
def rect_copied(): rect(); sel(); key("shift+c",.8); pts((80,150))
@doc
def rect_array(): 
    rect(); sel(); opt("shift+c",1.5); click(153,128,.5); t(3); key("Tab",.2); t(2); shot("ar1"); key("Return",1); key("shift+c",.8); shot("ar2"); ein(); pt(50,130); shot("ar3"); pt(130,150); shot("ar4"); arrow(); unein(); opt("shift+c",1.5); click(153,81,.4); key("Return",.8)
@doc
def rect_circular(): 
    rect(); sel(); opt("shift+c",1.5); click(153,153,.5); shot("m3"); key("Return",1); ein(); pt(110,150); shot("m4"); arrow(); unein(); opt("shift+c",1.5); click(153,81,.4); key("Return",.8)
@doc
def rect_scaled2():
    rect(); sel(); opt("shift+s",1.5); click(116,128,.6); shot("m5"); t(2); shot("m6"); key("Return",1.2); shot("m7")
@doc
def rect_duplicated(): rect(); sel(); cmd("d",1.2)
@doc
def rect_deleted_one(): draw("l",(40,60),(140,60)) if 0 else base(); rect(); sel((70,130)); key("BackSpace",1)
@doc
def rect_mirrored(): base(); opt("shift+i",1.4); key("Return",.8); arrow(); sel((90,130)); key("shift+i",.8); shot("m8"); click(*scr(90,170),after=1)
@doc
def rect_exploded(): rect(); sel(); key("shift+x",1.5); shot("m9"); key("Return",1.2); shot("m10")
@doc
def circle_exploded(): draw("c",(90,130),(120,130)); sel((120,130)); key("shift+x",1.5); shot("m11"); key("Return",1.2); shot("m12")
if __name__=="__main__": run()
