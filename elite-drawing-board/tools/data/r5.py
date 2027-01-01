exec(open('r3.py').read())
def tri(): poly('polygon',[(10,15),(20,15),(10,30)])
def P(*ops):
    def f():
        tri(); 
        if ops:
            pick(15,15)
            for o in ops: fmt(o)
    return f
def two(*after):
    def f():
        box(); app(); color(A['FillColor'],'yellow'); 
        draw('rect',10,12.5,20,17.5); pick(13,17.5); app(); color(A['FillColor'],'blue')
        for a in after: a()
    return f
def back(): fmt('back')
def dele(): draw('line',5,10,15,10); draw('line',5,20,15,20); pick(10,10); key('Delete',.8)
def boxsel(x0,y0,x1,y1): r.drag(X(x0),Y(y0),X(x1),Y(y1), steps=4, least=.6)
def copy(): 
    box(); c(500,84,least=.8); c(523,84,least=1.5); std(); field(STD['Left'],"20'"); field(STD['Top'],"25'")
def grp(nest=False, un=False):
    def f():
        draw('rect',5,10,10,15); draw('ellipse',12,10,17,15); boxsel(3,8,19,17); fmt('group')
        if nest:
            draw('line',5,20,17,20); arrow(); boxsel(3,8,19,22); fmt('group')
        if un: fmt('ungroup')
    return f
def bez():
    draw('bezier',5,10,20,20); pick(12.5,15); shot('bez-handles')
R = {
 'tri-base': P(), 'tri-rotate-right': P('rright'), 'tri-rotate-left': P('rleft'), 'tri-flip-h': P('fliph'), 'tri-flip-v': P('flipv'),
 'two-rects-base': two(), 'two-rects-back': two(back),
 'line-deleted': dele, 'rect-copy': copy,
 'group-nested': grp(nest=True), 'group-ungrouped': grp(un=True),
}
