from vc import *
U=9; ANGU=0
def units(u=None,ls=None,ang=None):
    global U,ANGU
    cmd("u",1.4)
    if ls: t(ls); key("Tab",.2)
    if ang is not None: popup(370,175,ang-ANGU); ANGU=ang
    if u is not None and u!=U: popup(370,216,u-U); U=u
    shot("units"); key("Return",1.2)
def two_levels():
    attrs(level=2); base(); unattr(level=2); line((40,130),(140,190))
@doc
def units_cm(): units(9); base()
@doc
def units_metre(): units(10); base()
@doc
def units_inch(): units(1); base()
@doc
def units_foot_inch(): units(5); base()
@doc
def units_foot(): units(4); base()
@doc
def linetype_scale2(): units(8,ls=2); withattr(type=2)
@doc
def linetype_scale1(): units(ls=1); withattr(type=2)
@doc
def angle_dms(): units(ang=1); base()
@doc
def angle_bearing(): units(ang=2); base()
@doc
def base_again(): units(ang=0); base()
@doc
def levels_both(): two_levels()
@doc
def levels_2hidden():
    two_levels(); cmd("l",1.4); click(245,88,.8); click(300,159,.6); shot("lv"); key("Return",1.4); shot("lv2")
@doc
def levels_back(): cmd("l",1.4); click(245,88,.6); shot("lv3"); key("Return",1); base()
@doc
def view_zoomed(): view(0,600,0); base(); 
@doc
def view_back(): view(0,300,0); base()
@doc
def markers_hidden(): withattr(marker=1); submenu(359,359,75,359,75); click(260,87,.4); shot("mk"); key("Return",1)
@doc
def markers_back(): submenu(359,359,75,359,75); click(260,87,.4); shot("mk2"); key("Return",1); base()
@doc
def order_line_rect(): base(); draw("b",(60,90),(120,150))
@doc
def order_rect_line(): draw("b",(60,90),(120,150)); base()
@doc
def colours():
    for i,c in enumerate((1,35,95,101,140,210,216,255)): attrs(colour=c); line((40,100+10*i),(140,100+10*i))
@doc
def linetypes():
    for i in range(1,9): attrs(type=i); line((40,90+10*i),(160,90+10*i))
    attrs(type=1)
@doc
def widths():
    for i in range(1,8): attrs(width=i); line((40,90+10*i),(140,90+10*i))
    attrs(width=1)
@doc
def everything():
    base(); draw("b",(20,170),(60,195)); draw("c",(90,182),(100,182)); draw("j",(120,175),(120,190),(140,182.5))
    draw("p",(160,182),(160,192)); draw("a",(150,130),(160,140),(170,130)); draw("s",(20,140),(60,140),(40,165)); draw("w",(20,120))
    putext("Alles",(100,150),8,8); key("d",.6); pts((40,100),(140,100),(90,85),(75,87))
@doc
def group_all(): base(); draw("b",(60,170),(120,190))
@doc
def group_only():
    base(); draw("b",(60,170),(120,190)); click(38,39,.8); click(*scr(90,190),after=1); shot("gr")
    cmd("s",.2); wait("save"); click(240,251,.4); shot("gr2"); time.sleep(.2)
    t("group-member"); key("Return",2); shot("gr3"); nogroup()
@doc
def dim_units_inch(): units(1); key("d",.6); pts((40,100),(140,100),(90,120),(75,122))
@doc
def dim_units_cm(): units(9); key("d",.6); pts((40,100),(140,100),(90,120),(75,122))
@doc
def text_rotated45(): units(8); putext("Lochplatte",(60,110),5,5); arrow(); cmd("e",1.5)
if __name__=="__main__":
    U=1
    if see("save"): click(328,226,1)
    run()
