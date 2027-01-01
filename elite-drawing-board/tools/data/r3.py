exec(open('r2.py').read())
COL = dict(white=(0,0),black=(0,1),silver=(0,2),red=(1,0),maroon=(1,1),yellow=(1,2),lime=(2,0),green=(2,1),aqua=(2,2),blue=(3,0),navy=(3,1),fuchsia=(3,2))
def color(rowy, name, x=100, btn=334):
    rr,cc = COL[name]; c(x,rowy); c(btn,rowy); c(272+18*cc-(334-btn), rowy-156+18*rr, least=.5)
def drop(rowy, opty, x=100):
    c(x,rowy); c(334,rowy); c(200,opty, least=.5)
LS = dict(dash=421,dot=439,dashdot=458,dashdotdot=477,invisible=496)
FS = dict(transparent=348,horizontal=367,vertical=386,updiag=405,downdiag=424,cross=442,diagcross=461)
SH = dict(light=493,normal=512,solid=531)
def L(*steps):
    def f():
        line(); app()
        for s in steps: s()
    return f
def B(*steps):
    def f():
        box(); app()
        for s in steps: s()
    return f
A = APP
def off(x, y):
    def f():
        for row, v in ((568, x), (585, y)):
            c(200,row); key('Home',.1); key('shift+End',.1); ty(v); key('Return',.4)
    return f
R = {
 'line-red': L(lambda: color(A['LineColor'],'red')),
 'line-blue': L(lambda: color(A['LineColor'],'blue')),
 'line-width-100': L(lambda: field(A['LineWidth'],'100')),
 'line-dash': L(lambda: drop(A['LineStyle'],LS['dash'])),
 'line-dot': L(lambda: drop(A['LineStyle'],LS['dot'])),
 'line-dashdot': L(lambda: drop(A['LineStyle'],LS['dashdot'])),
 'line-dashdotdot': L(lambda: drop(A['LineStyle'],LS['dashdotdot'])),
 'line-invisible': L(lambda: drop(A['LineStyle'],LS['invisible'])),
 'rect-fill-yellow': B(lambda: color(A['FillColor'],'yellow')),
 'rect-fill-blue': B(lambda: color(A['FillColor'],'blue')),
 'rect-fill-transparent': B(lambda: color(A['FillColor'],'blue'), lambda: drop(A['FillStyle'],FS['transparent'])),
 'rect-fill-horizontal': B(lambda: color(A['FillColor'],'blue'), lambda: drop(A['FillStyle'],FS['horizontal'])),
 'rect-fill-vertical': B(lambda: color(A['FillColor'],'blue'), lambda: drop(A['FillStyle'],FS['vertical'])),
 'rect-fill-updiag': B(lambda: color(A['FillColor'],'blue'), lambda: drop(A['FillStyle'],FS['updiag'])),
 'rect-fill-downdiag': B(lambda: color(A['FillColor'],'blue'), lambda: drop(A['FillStyle'],FS['downdiag'])),
 'rect-fill-cross': B(lambda: drop(A['FillStyle'],FS['cross'])),
 'rect-fill-diagcross': B(lambda: color(A['FillColor'],'blue'), lambda: drop(A['FillStyle'],FS['diagcross'])),
 'rect-fill-cross-blue': B(lambda: color(A['FillColor'],'blue'), lambda: drop(A['FillStyle'],FS['cross'])),
 'rect-shadow-light': B(off("2'","2'"), lambda: drop(A['Shadow'],SH['light'])),
 'rect-shadow-solid': B(off("2'","2'"), lambda: drop(A['Shadow'],SH['solid'])),
 'rect-shadow-offset-red': B(off("3'","1'"), lambda: drop(A['Shadow'],SH['solid']), lambda: color(A['ShadowColor'],'red')),
}
