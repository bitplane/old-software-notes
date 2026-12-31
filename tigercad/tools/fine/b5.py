from drv import *
from b4 import tee, grabbed, base, RECT
def item(top, n): key("alt+"+top); time.sleep(.35); [key("Down") for i in range(n)]; key("Return"); time.sleep(.4)
def frame(x=300,y=200): rectangle(x,y); key("Escape"); O(0,0)
def region(p=(60,0)): key("Escape"); pick(*p); item("r",0); key("Escape"); pick(*p)
def hatch(k):          # 0 none, 1 left, 2 right
    item("r",10); wait("Hatch"); time.sleep(.2); click(435, (351,373,399)[k]); click(467,438); main()
def hat(k, make=frame, p=(60,0)):
    def f(): make(); region(p); (hatch(k) if k is not None else None)
    return f
def disc(): circle(200)
def dome(): O(0,0); L(200,0); O(200,0); P(0,0); item("d",4); key("Escape"); O(0,0)
def hexa(): item("d",13); wait("olygon"); time.sleep(.2); key("End","shift+Home"); typ(6); key("Tab","End","shift+Home"); typ(100); key("Return"); main(); paste(0,0)
def corner6():
    O(0,0)
    for p in ((200,0),(200,80),(80,80),(80,160),(0,160),(0,0)): L(*p)
def crossed(): O(-100,100); L(400,100); O(50,50); L(250,50); O(50,250); L(250,250); O(150,150); circle(40); O(0,0); frame(); 
def regop(n, word, outside=False, overlap=None, split=False, ref=None):
    def f():
        crossed(); region()
        if ref: P(*ref)
        item("r",n); wait(word); time.sleep(.2)
        if outside: click(439,344)
        if overlap: click(439,417)
        if split: tick(439,448,word)
        grab("dlg_%d%d%d%d"%(n,outside,bool(overlap),split)); click(495,503); main()
    return f
def frames2():
    frame(200,100); region((60,0)); hatch(1); key("Escape"); O(250,0); rectangle(450,100); key("Escape"); O(0,0); region((310,0)); hatch(2)
def big():
    corner6(); region(); hatch(1); key("Escape","Escape"); O(40,120); circle(30); style(0,2,0,0); O(-20,40); L(220,40); style()
    O(0,0); pick(150,0); P(200,0); dim("l"); paste(100,-50)
    menu("s","t"); field("Text Height",15); textbox("STEP 1"); paste(0,200)
    menu("s","c"); O(0,160); L(200,80); menu("s","c")
def many():
    tee(); pick(60,0); pick(0,30); popup("style"); wait("Line S"); click(603,472); main(); pick(60,0); pick(0,30); P(0,0); key("ctrl+x"); time.sleep(.3)
    for y in (0,100): O(0,y); P(120,y); menu("c","m","r"); field("Row",100)
    key("Escape","Escape")
def two(a,b,c): O(*a); L(*b); L(*c); key("Escape"); O(0,0)
def ell(w,h):
    def f(): two((0,0),(w,0),(w,h)); pick(w*.3,0); pick(w,h*.3); item("d",10)
    return f
def fit(*pts):
    def f():
        O(*pts[0]); [L(*p) for p in pts[1:]]; key("Escape"); O(0,0); a,b=pts[0],pts[1]; pick(a[0]+(b[0]-a[0])*.3, a[1]+(b[1]-a[1])*.3); item("d",9); time.sleep(.5)
    return f
def par(n, off):
    def f():
        O(0,0); circle(100); key("Escape"); pick(40,30); P(200,0); item("d",12); wait("Parallel","Offset"); time.sleep(.2); grab("par"); key("End","shift+Home"); typ(off); key("Tab","End","shift+Home"); typ(n); key("Return"); main()
    return f
def other():
    O(0,0); L(300,0); O(150,-150); L(150,150); key("Escape"); O(0,0)
J = {
 "frame": frame, "region-none": hat(None), "hatch-on-line-left": hat(1), "hatch-on-line-right": hat(2), "hatch-back-to-none": lambda: (hat(1)(), key("Escape"), pick(60,0), hatch(0)),
 "region-on-top-line": hat(1, frame, (60,200)),
 "circle-200": disc, "hatch-circle-left": hat(1, disc, (80,60)), "hatch-circle-right": hat(2, disc, (80,60)), "region-circle": hat(None, disc, (80,60)),
 "hatch-dome": hat(1, dome), "hatch-dome-on-arc": hat(1, dome, (180,60)), "hatch-hexagon": hat(1, hexa, (0,-86.602540)), "hatch-six-corners": hat(1, corner6),
 "hatch-two-shapes": frames2, "hatch-owner-deleted": lambda: (hat(1)(), key("Escape"), pick(60,0), key("Delete")),
 "hatch-copied-scaled-2": lambda: (hat(1, lambda: frame(100,80), (40,0))(), key("Escape"), pick(40,0), pick(100,45), pick(40,80), pick(0,45), P(0,0), key("ctrl+c"), time.sleep(.3), menu("c","t","s"), field("Scale",2), paste(150,0)),
 "crossed-before": crossed, "region-delete-inside": regop(1,"Region Delete"), "region-delete-outside": regop(1,"Region Delete",True), "region-delete-overlapping": regop(1,"Region Delete",overlap=True), "region-delete-split": regop(1,"Region Delete",overlap=True,split=True),
 "region-trim-inside": regop(2,"Region Trim"), "region-trim-outside": regop(2,"Region Trim",True), "region-move-stretch": regop(5,"Region Move",ref=(0,-300)),
 "region-to-construction": regop(9,"Region Construction"),
 "construction-erased": lambda: (menu("s","c"), L(100,50), menu("s","c"), O(0,60), L(100,110), item("e",2)),
 "text-in-construction-mode": lambda: (menu("s","c"), menu("s","t"), field("Text Height",25), textbox("Shelf"), paste(0,0), menu("s","c")),
 "copy-settings": lambda: (style(2,1,0,0), L(100,50), style(), key("Escape"), O(0,0), pick(60,30), item("s",5), key("Escape"), O(0,60), L(100,110)),
 "crossing-before": other, "crossing-joined-right-down": lambda: (other(), pick(230,0), pick(150,-80), key("j")), "crossing-joined-left-up": lambda: (other(), pick(60,0), pick(150,80), key("j")),
 "ellipse-200x100": ell(200,100), "ellipse-200x200": ell(200,200), "curve-4-points": fit((0,0),(100,150),(200,0),(300,150)), "curve-5-points": fit((0,0),(100,150),(200,0),(300,150),(400,0)),
 "circles-parallel-20-twice": par(2,20),
 "line-tangent-from-origin": lambda: (O(200,0), circle(100), key("Escape"), O(0,0), pick(240,30), P(200,60), item("d",11)),
 "everything": big, "many-400-lines": many,
}
J.pop("corner-joined-other-side", None)
if __name__ == "__main__": run(J)
