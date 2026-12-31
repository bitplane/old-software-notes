from drv import *
def tee(): O(0,0); L(100,0); O(0,0); L(0,50); key("Escape"); O(0,0)        # an L shape, not symmetrical
def grabbed(cut=False): pick(60,0); pick(0,30); P(0,0); key("ctrl+x" if cut else "ctrl+c"); time.sleep(.3)
def tr(*m, val=None, word=None, at=(150,100)):
    def f():
        tee(); grabbed(); menu("c","t",*m)
        if word: field(word, val)
        paste(*at)
    return f
def base(): L(100,50); key("Escape"); O(0,0); pick(60,30)
def pstyle(thick=1,dash=0,start=0,end=0, use=(1,1,1,1)):
    popup("style"); wait("Line Styles"); time.sleep(.2)
    for x,v,s in zip((301,420,542,665),(thick,dash,start,end),(1,0,0,0)):
        if v!=s: click(x, ROW[v])
    for x,u in zip((313,430,550,667),use):
        if not u: click(x, 435)
    click(603,472); main()
def styled(before, after, use=(1,1,1,1)):
    def f(): 
        if before: style(*before)
        base(); pstyle(*after, use=use)
    return f
def two(): L(100,50); O(0,60); L(100,110); key("Escape"); O(0,0)
def text(h=25): menu("s","t"); field("Text Height",h); textbox("Shelf"); paste(0,0)
def corner(): O(0,0); L(200,0); O(150,-50); L(150,150); key("Escape"); O(0,0)
def fil(r):
    def f(): corner(); menu("s","r"); field("Current Radius", r); pick(60,0); pick(150,100); key("f"); time.sleep(.3)
    return f
def extarc(first): 
    def f(): O(0,0); L(100,0); O(200,-50); L(200,150); key("Escape"); [pick(*p) for p in (((200,100),(60,0)) if first else ((60,0),(200,100)))]; key("e"); time.sleep(.3)
    return f
def rowof(n):
    def f(): O(0,0); circle(100); key("Escape"); pick(40,30); P(0,0); key("ctrl+c"); time.sleep(.3); P(120,0); menu("c","m","r"); field("Row", n); key("Escape","Escape")
    return f
def arcof(n, a, rot=True, between=False):
    def f():
        tee(); grabbed(True); O(0,0); P(150,0); menu("c","m","a"); wait("Around"); time.sleep(.2); key("End","shift+Home"); typ(n); key("Tab","End","shift+Home"); typ(a)
        if between: click(527,397)
        if not rot: tick(519,447,"Around")
        click(523,498); main(); key("Escape","Escape")
    return f
def many():
    tee(); grabbed(True); O(-400,-250); P(-360,-250); menu("c","m","r"); field("Row", 20); key("Escape","Escape")
    # a row of 20 L shapes
RECT = dict(delete=37, trim=54, copy=72, cut=89, move=105, style=122, height=139, normal=156, construction=173, highlight=190)
def rect(a, b, what):
    x1,y1=scr(*a); x2,y2=scr(*b); xdo("mousemove",round(x1),round(y1)); time.sleep(.2); xdo("mousedown",3); time.sleep(.2)
    xdo("mousemove",round((x1+x2)/2),round((y1+y2)/2)); time.sleep(.2); xdo("mousemove",round(x2),round(y2)); time.sleep(.3); xdo("mouseup",3); time.sleep(.6)
    if y2+200>745: raise RuntimeError("menu would be too low")
    click(x2+40, y2+RECT[what]); time.sleep(.4)
J = {
 "ell-shape": tee, "copy-pasted": lambda: (tee(), grabbed(), paste(150,100)), "copy-pasted-twice": lambda: (tee(), grabbed(), P(150,100), key("ctrl+v"), P(-150,-100), key("ctrl+v","Escape","Escape")),
 "cut-pasted": lambda: (tee(), grabbed(True), paste(150,100)),
 "copy-rotated-30": tr("r", val=30, word="Orientation"), "copy-rotated-90": tr("r", val=90, word="Orientation"), "copy-scaled-2": tr("s", val=2, word="Scale"), "copy-scaled-half": tr("s", val=0.5, word="Scale"),
 "copy-mirrored-horizontal": tr("m","h"), "copy-mirrored-vertical": tr("m","v"),
 "row-of-5": rowof(5), "round-6-turned": arcof(6,60), "round-6-upright": arcof(6,60,False), "round-4-over-90": arcof(4,90,True,True),
 "line-moved-by-0-100": lambda: (base(), P(0,100), popup("move")),
 "line-deleted": lambda: (two(), pick(60,30), key("Delete")), "line-deleted-other": lambda: (two(), pick(60,90), key("Delete")), "lines-before-delete": two,
 "line-delete-undone": lambda: (two(), pick(60,30), key("Delete"), time.sleep(.3), key("ctrl+z")),
 "line-delete-undone-redone": lambda: (two(), pick(60,30), key("Delete"), time.sleep(.3), key("ctrl+z"), menu("e","r")),
 "line-changed-to-thick-dashed": styled(None,(2,1,0,0)), "line-changed-dash-only": styled((2,0,0,2),(1,1,0,0),(0,1,0,0)),
 "line-changed-to-construction": lambda: (base(), popup("construction")), "construction-changed-to-normal": lambda: (menu("s","c"), base(), menu("s","c"), popup("normal")),

 "text-changed-height-50": lambda: (text(), pick(0,0), popup("height"), field("Text Height",50)),
 "text-changed-word": lambda: (text(), pick(0,0), popup("text"), field("Text","Bracket")),
 "corner-before": corner, "fillet-radius-10": fil(10), "fillet-radius-50": fil(50),
 "corner-joined": lambda: (corner(), pick(60,0), pick(150,100), key("j")),
 "extend-horizontal": extarc(True), "extend-vertical": extarc(False),
}
if __name__ == "__main__": run(J)
