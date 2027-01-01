def box(n='rect', l="5'", t="10'", w="10'", h="5'"):
    draw(n,5,10,15,15); pick(8,10 if n in('rect','rrect') else 12.5)
    setstd(Left=l, Top=t, Width=w, Height=h)
def line(a="5'",b="10'",cc="15'",d="10'"):
    draw('line',5,10,15,10); pick(10,10); setstd(StartX=a, StartY=b, EndX=cc, EndY=d)
def lxy(*v): return lambda: line(*v)
def dr(n,*q): return lambda: draw(n,*q)
def el(w,h): 
    def f():
        draw('ellipse',5,10,15,20); pick(10,10); setstd(Left="5'", Top="10'", Width=w, Height=h)
    return f
def rectbase(): box()
def circle(): draw('ellipse',5,10,15,20); pick(10,10); setstd(Left="5'",Top="10'",Width="10'",Height="10'")
def neg():
    draw('line',5,10,15,10); r.drag(X(10),Y(10),X(0),Y(7), steps=6)
R = {
 'line-base': lxy("5'","10'","15'","10'"),
 'line-fraction': lxy("5'3.25\"","10'1.5\"","15'7.75\"","12'0.125\""),
 'line-negative': neg,
 'line-huge': lxy("0'","10'","10000'","10'"),
 'line-tiny': lxy("5'","10'","5'0.25\"","10'"),
 'line-vertical': lxy("5'","10'","5'","30'"),
 'line-zero': lxy("5'","10'","5'","10'"),
 'rect-base': rectbase,
 'rect-reversed-drag': dr('rect',15,15,5,10),
 'circle': circle,
 'ellipse-wide': el("20'","2'6\""),
 'arc-drag-down-right': dr('arc',5,10,15,15),
 'arc-drag-up-right': dr('arc',5,15,15,10),
 'arc-drag-down-left': dr('arc',15,10,5,15),
 'arc-drag-up-left': dr('arc',15,15,5,10),
 'pie-drag-up-left': dr('pie',15,15,5,10),
 'chord-drag-up-right': dr('chord',5,15,15,10),
 'polyline-5': lambda: poly('polyline',[(5,10),(10,20),(15,10),(20,20),(25,10)]),
 'polygon-5': lambda: poly('polygon',[(10,10),(20,15),(17,25),(7,25),(4,15)]),
 'polygon-star': lambda: poly('polygon',[(15,10),(21,27),(6,16),(24,16),(9,27)]),
}
