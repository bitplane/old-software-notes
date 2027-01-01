exec(open('r3.py').read())
def hdrag(a,b,cc,d): r.drag(a,b,cc,d, steps=6, least=.8)
def bezc():
    draw('bezier',5,20,20,30); arrow(); pick(8,22); c(87,31,least=1); c(148,175,least=2)
    hdrag(715,451,715,539); hdrag(781,495,781,407); key('Escape'); arrow()
def arcto(n, x, y):
    def f():
        draw(n,20,10,30,20); pick(27.07,12.93); hdrag(979,407,X(x),Y(y))
    return f
def dim(*st):
    def f():
        draw('dim',5,10,20,10); pick(8,10); app()
        for s in st: s()
    return f
def fv(row, v): return lambda: (c(200,row), key('Home',.1), key('shift+End',.1), ty(v), key('Return',.6))
def starfill(): poly('polygon',[(15,10),(21,27),(6,16),(24,16),(9,27)]); pick(10,16); app(); color(A['FillColor'],'blue')
def many():
    for i in range(10): 
        tool('line'); drag(2+i*.5,3,2+i*.5,5)
    arrow(); r.drag(X(1),Y(2),X(8),Y(6), steps=4, least=.6); fmt('group'); c(500,84,least=.8)
    for k in range(1,20):
        col,row = k%4, k//4
        c(523,84,least=.9); std(); field(STD['Left'], f"{2+col*7}'") ; field(STD['Top'], f"{3+row*5}'")
R = {'bezier-curve': bezc, 'arc-end-bottom': arcto('arc',20,30), 'arc-end-left': arcto('arc',10,20), 'pie-end-left': arcto('pie',10,20),
 'dim-base': dim(), 'dim-red': dim(lambda: color(502,'red',x=200,btn=317)), 'dim-arrow-12in': dim(fv(553,'12"'), fv(570,'12"')), 'dim-open-arrow': dim(lambda: (c(200,587), c(317,587), c(200,489,least=.6))), 'dim-no-arrow': dim(lambda: (c(200,587), c(317,587), c(200,394,least=.6))),
 'polygon-star-blue': starfill, 'many-200-lines': many}
