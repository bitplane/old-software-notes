# Drawings by name. Run: dc.py DISPLAY draw.py  with the names in tools/todo (one line).
def reset(): load("t1", 3)
def ln(a, b, cmd="l"):
    at(*a); keys("e"+cmd, .45); press(); click(*b); keys("x"); 
def poly(*v):
    at(*v[0]); keys("et", .45)
    for p in v[1:]: click(*p)
    keys("x")
def case(y): menu("param","alpha"); hclick(122, y); hclick(187, 302); nap(1.5)
def txt(c, r, s, cmd="a"): text(c, r, cmd, s)
BASE = ((8,8),(20,8))
def base(): ln(*BASE)
def corner(): ln((8,8),(14,8)); ln((14,8),(14,14)); redraw()
def edit(hover, cmd, to=None):
    at(*hover); keys("l", 1)
    if to: at(*to); nap(.5)
    keys(cmd, 1); keys("x"); redraw()
def qarc(s, d, c): arc(s, d, c)
def hatch(spacing, dirn, weight):
    group((10,8),(22,18)); keys("f", .8); keys(spacing, .8); keys(dirn, .8); keys(weight, 2.5); keys("x"); redraw()
def hbox(): poly((10,8),(22,8),(22,18),(10,18),(10,8))
def dim(c1r1, c2r2, place, hv, typed=None, center=True):
    ln(c1r1, c2r2); redraw()
    at((c1r1[0]+c2r2[0])//2, (c1r1[1]+c2r2[1])//2); keys("l",1); keys("f",1); keys(hv,1); at(*place); nap(.5)
    if center: keys("c",1)
    else: key("Return"); nap(1)
    if typed: key("Return"); nap(1); type_(typed); key("Return"); nap(1.5)
    else: keys("c",1.5)
    keys("x"); redraw()
def gbase(): sym(12,10,"EG"); ln((12,10),(18,10)); ln((18,10),(18,14)); redraw()
def gmove(cmd, to):
    group((10,8),(20,16)); keys("s",1.2); at(*to); nap(.5); keys(cmd,1.5); keys("x"); redraw()
def unit_dlg(fields=(), toggles=()):
    menu("param","unit")
    for y,v in fields: num(279, y, v)
    for y in toggles: hclick(122, y)
    hclick(187,295); nap(1.5)
def gridset(y): menu("param","grid"); hclick(123,y); hclick(185,281); nap(1)
def level_entry(n): keys("v",.8); type_(str(n)); key("Return"); nap(1)

D = {}
def d(f): D[f.__name__.replace("_","-")] = f; return f
@d
def line_base(): base()
@d
def line_reversed(): ln((20,8),(8,8))
@d
def line_vertical(): ln((12,6),(12,18))
@d
def line_diagonal(): ln((8,8),(20,14))
@d
def line_dash4(): ln(*BASE, cmd="d")
@d
def line_dash2(): ln(*BASE, cmd="c")
@d
def line_two(): base(); ln((8,12),(20,12))
@d
def polyline_open(): poly((8,8),(20,8),(20,14),(14,18))
@d
def polyline_closed(): poly((8,8),(20,8),(20,16),(8,16),(8,8))
@d
def corner_base(): corner()
@d
def corner_m(): corner(); edit((13,8),"m",(18,11))
@d
def corner_j(): corner(); edit((13,8),"j",(18,11))
@d
def corner_k(): corner(); edit((13,8),"k",(18,11))
@d
def line_split(): base(); redraw(); edit((11,8),"l",(14,14))
@d
def line_deleted(): base(); ln((8,12),(20,12)); redraw(); edit((14,8),"d")
@d
def line_all_deleted(): base(); redraw(); edit((14,8),"d")
@d
def turn30(): base(); redraw(); turn((11,8),"+","30",False)
@d
def turn30_arc(): base(); redraw(); turn((11,8),"+","30",True)
@d
def turn_minus90(): base(); redraw(); turn((17,8),"-","90",False)
@d
def arc_quarter(): arc((20,12),(14,6),(14,12))
@d
def arc_quarter_swapped(): arc((14,6),(20,12),(14,12))
@d
def arc_half(): arc((20,12),(8,12),(14,12))
@d
def arc_across_0(): arc((18,8),(18,16),(14,12))
@d
def arc_circle(): arc((20,12),(20,12),(14,12))
@d
def arc_big_small(): arc((24,14),(24,14),(16,14)); arc((18,14),(18,14),(16,14))
@d
def arc_deleted(): base(); arc((20,14),(20,14),(16,14)); redraw(); at(20,14); keys("r",1.2); keys("d",1.2); keys("x"); redraw()
@d
def text_left(): txt(16,12,"DYNAMIC","a")
@d
def text_center(): txt(16,12,"DYNAMIC","f")
@d
def text_right(): txt(16,12,"DYNAMIC","j")
@d
def text_up_bottom(): txt(16,14,"DYNAMIC","b")
@d
def text_up_center(): txt(16,14,"DYNAMIC","g")
@d
def text_up_top(): txt(16,14,"DYNAMIC","k")
@d
def text_size80(): case(122); txt(12,12,"SIZE TEXT 123")
@d
def text_size200(): case(262); txt(12,12,"SIZE TEXT 123")
@d
def text_lowercase(): case(182); txt(12,12,"Lower Case abc XYZ")
@d
def text_reverse(): case(222); txt(16,12,"REVERSE 123")
@d
def text_nonprint(): base(); case(102); txt(12,12,"NOT PRINTED")
@d
def text_all_sizes():
    for i,(y,n) in enumerate(((122,"80"),(142,"100"),(162,"120"),(202,"140"),(242,"175"),(262,"200"))):
        case(y); txt(10,6+i*3,"SIZE "+n)
@d
def text_punctuation(): txt(8,8,"!\"#$%&'()*+,-./"); txt(8,11,":;<=>?@[\\]^_`{|}~"); txt(8,14,"O0 o0 0123456789")
@d
def text_long(): txt(6,10,"THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789")
@d
def text_one_char(): txt(12,12,"A")
@d
def text_spaces(): txt(12,12,"  TWO SPACES  ")
@d
def text_moved(): txt(12,12,"MOVE ME"); redraw(); at(12,12); keys("a",1.2); at(20,16); nap(.5); keys("m",1.2); keys("x"); redraw()
@d
def text_deleted(): txt(12,12,"GONE"); txt(12,16,"KEPT"); redraw(); at(12,12); keys("a",1.2); keys("d",1.2); keys("x"); redraw()
def sheet(first, rest):
    for i,ch in enumerate(rest):
        c, r = 8+(i%7)*4, 6+(i//7)*4
        sym(c, r, first+ch); txt(c, r+1, first+ch)
@d
def sym_one(): sym(14,12,"EG")
@d
def sym_moved(): sym(14,12,"EG"); redraw(); at(14,12); keys("s",1.2); at(22,16); nap(.5); keys("m",1.2); keys("x"); redraw()
@d
def sym_repeat():
    sym(10,12,"EG")
    for c in (16,22): at(c,12); keys("ez",.8); keys("x")
@d
def sym_arrows():
    for i,code in enumerate(("SB","ZB","SG","SC")):
        sym(10+i*6,12,code); txt(10+i*6,15,code)
@d
def sym_sheet_e(): sheet("E","ABCDEFGHIJKLM")
@d
def sym_sheet_s(): sheet("S","ABCDEFGHIJKLM")
@d
def pseudo_one(): pseudo(14,12,"OUTLET","ARCH1")
@d
def pseudo_twice(): pseudo(14,12,"OUTLET","ARCH1"); pseudo(22,12,"OUTLET")
@d
def pseudo_moved(): pseudo(14,12,"OUTLET","ARCH1"); redraw(); at(14,12); keys("p",1.5); at(22,16); nap(.5); keys("m",1.2); keys("x"); redraw()
@d
def pseudo_deleted(): base(); pseudo(14,12,"OUTLET","ARCH1"); redraw(); at(14,12); keys("p",1.5); keys("d",1.2); keys("x"); redraw()
@d
def pseudo_sink(): pseudo(16,12,"SINK","ARCH1")
@d
def pseudo_fields(): pseudo(14,12,"RES1?7?8?R9?47K","MISC")
@d
def pseudo_fields_blank(): pseudo(14,12,"RES1","MISC")
@d
def pseudo_7400(): pseudo(16,12,"74103-A","LIB7400")
@d
def group_base(): gbase()
@d
def group_moved(): gbase(); gmove("m",(22,16))
@d
def group_repeated(): gbase(); gmove("r",(22,16))
@d
def group_deleted(): gbase(); ln((24,8),(30,8)); redraw(); group((10,8),(20,16)); keys("d",1.5); keys("x"); redraw()
@d
def group_relevel():
    gbase(); menu("param","level")
    for x_,y_,v in ((295,114,"1"),(295,134,"2"),(442,114,"1"),(442,134,"2")): num(x_,y_,v)
    hclick(187,308); nap(2); level_entry(2); group((10,8),(20,16)); keys("v",1); keys("s",1.2); at(12,18); nap(.5); keys("m",1.5); keys("x"); redraw(); level_entry(1)
@d
def hatch_left(): hbox(); hatch("e","l","m")
@d
def hatch_right(): hbox(); hatch("e","r","m")
@d
def hatch_second(): hbox(); hatch("s","l","m")
@d
def hatch_fourth(): hbox(); hatch("f","l","m")
@d
def hatch_weight_n(): hbox(); hatch("f","l","n")
@d
def hatch_weight_o(): hbox(); hatch("f","l","o")
@d
def hatch_weight_p(): hbox(); hatch("f","l","p")
@d
def dim_vertical(): dim((14,8),(14,18),(9,13),"v")
@d
def dim_typed(): dim((10,14),(22,14),(16,10),"h",typed="12 MM")
@d
def dim_at_pointer(): dim((10,14),(22,14),(13,10),"h",center=False)
@d
def level_2(): level_entry(2); base(); level_entry(1)
@d
def level_5(): level_entry(5); base(); level_entry(1)
@d
def level_1005(): level_entry(1005); base(); level_entry(1)
@d
def level_9999(): level_entry(9999); base(); level_entry(1)
@d
def level_mixed():
    for i,n in enumerate((1,2,3,1001,2001,3001)):
        level_entry(n); ln((8,6+i*3),(20,6+i*3)); txt(22,6+i*3,"V%d"%n)
    level_entry(1)
@d
def level_display_1():
    base(); level_entry(2); ln((8,12),(20,12)); level_entry(1)
    menu("param","level"); num(295,114,"1"); hclick(187,308); nap(1.5)
# settings: the same line, one thing changed in the .dbm
@d
def set_unit500(): unit_dlg(fields=((104,"500"),)); base()
@d
def set_weights(): unit_dlg(fields=((124,"111"),(142,"222"),(162,"333"),(182,"444"))); base()
@d
def set_third_off(): unit_dlg(toggles=(202,)); base()
@d
def set_inches(): unit_dlg(toggles=(222,)); base()
@d
def set_metric(): unit_dlg(toggles=(242,)); base()
@d
def set_grid_unit(): gridset(102); base()
@d
def set_grid_16(): gridset(181); ln((9,9),(21,13))
@d
def set_linesnap_hv(): menu("param","linesnap"); hclick(122,102); hclick(187,168); nap(1); base()
@d
def set_slash_zero(): menu("param","lettering"); hclick(122,122); hclick(187,155); nap(1); base()
@d
def set_alpha200(): menu("param","alpha"); hclick(122,262); hclick(187,302); nap(1); txt(12,12,"ALPHA 200")
@d
def set_view66(): base(); menu("param","window"); num(213,102,"66"); hclick(187,168); nap(3)
@d
def set_ratio2(): menu("param","window"); num(403,122,"2"); hclick(187,168); nap(2); txt(12,12,"RATIO 2 123")
@d
def set_position(): base(); menu("param","position"); num(215,108,"5"); num(351,108,"3"); hclick(187,142); nap(3)
@d
def set_iso_off(): menu("param","partial"); hclick(122,162); hclick(187,195); nap(2); base()
@d
def set_lines_hidden(): base(); txt(12,12,"LINES OFF"); menu("param","partial"); hclick(122,142); hclick(187,195); nap(3)
@d
def far_position():
    menu("param","position"); num(215,108,"501"); num(351,108,"700"); hclick(187,142); nap(3)
    ln((8,8),(20,8)); ln((8,12),(20,16))
@d
def everything():
    base(); ln((8,10),(20,10),"d"); ln((8,12),(20,12),"c"); poly((24,6),(32,6),(32,10),(24,10),(24,6)); arc((30,15),(30,15),(28,15)); arc((24,18),(20,14),(20,18))
    txt(8,16,"ALL IN ONE"); sym(8,20,"EG"); pseudo(14,20,"OUTLET","ARCH1"); level_entry(2); ln((8,6),(20,6)); level_entry(1)
@d
def many():
    for i in range(20): ln((6+i,5),(6+i,10)); 
    for i in range(20): ln((6,12+i*0.5),(14,12+i*0.5))
    for i in range(20): arc((18+i*0.5,14),(18+i*0.5,14),(18,14))
    for i in range(12): txt(18+(i%2)*7, 18+(i//2), "ITEM %d"%(i+1))

dirty = True
def warm():                      # the first File requester after a boot reads the floppy: wait for it
    menu("file", "in", 10); indir(); nap(4); field(300, 241, "t1"); nap(1); hclick(143, 263); nap(6)
def restart(): subprocess.run(["bash", os.path.join(os.path.dirname(W), "tools", "start.sh")], check=True, timeout=200); warm()
for name in open(os.path.join(os.path.dirname(W), "tools", "todo")).read().split():
    keys("x"); keys("x")
    if dirty: reset()
    clear_all()
    try: D[name]()
    except Exception as e: print("ERR", name, e, flush=True); restart(); dirty = True; continue
    dirty = name.startswith(("set-", "level-", "far", "text-"))
    if not save(name): restart(); dirty = True; continue
    print(name, open(f"{W}/results/{name}.drw", encoding="latin1").read().replace("\n"," ")[:420], flush=True)
