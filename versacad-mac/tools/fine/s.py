from vc import *
def lib():
    if not see("library"): cmd("b",1.8); t("library"); key("Return",1.8)
def place(cell,*l,sh=None):
    lib(); click((106,129)[cell-1],310,after=.9); ein()
    for p in l: pt(*p)
    if sh: shot(sh)
    arrow(); unein()
def sopts(*cl,vals=()):
    lib(); click(106,352,1.2)
    for c in cl: click(*c,after=.4)
    for v in vals: t(v); key("Tab",.2)
    shot("sopt"); key("Return",1)
@doc
def symbol(): place(1,(80,150),sh="s1")
@doc
def symbol_twice(): place(1,(80,150),(120,100),sh="s2")
@doc
def symbol_two_kinds(): place(1,(80,150)); place(2,(150,150))
@doc
def symbol_mirrored(): sopts((244,79)); place(1,(80,150)); sopts((244,79))
@doc
def symbol_scaled_2x1(): sopts((231,183),vals=(2,1)); place(1,(80,150)); sopts((231,183))
@doc
def symbol_rotated45(): place(1,(80,150)); cmd("e",1.5); shot("s3")
@doc
def symbol_cut_out(): lib(); base(); sopts((244,112)); place(1,(80,150)); sopts((244,112))
@doc
def symbol_attributes(): attrs(colour=35,level=2); sopts((244,143)); place(1,(80,150)); sopts((244,143)); unattr(colour=1,level=1)
@doc
def symbol_exploded(): place(1,(80,150)); key("shift+x",1.5); shot("s4"); key("Return",1.2); shot("s5")
if __name__=="__main__":
    if "FIX" in sys.argv: sys.argv.remove("FIX"); key("Return",1); arrow(); unein(); shot("s0")
    run()
