@dr
def rectcol():
    newd('RECTCOL'); rect(); pen1('c','e'); s.group('h',add=[(0,-4,0)]); s.still(); s.out(); pen1('c','o')
@dr
def circle(): newd('CIRCLE'); s.curve('r',(0,0,0),(5,0,0),s=24)
@dr
def circle8(): newd('CIRCLE8'); s.curve('r',(0,0,0),(5,0,0),s=8)
@dr
def arc90(): newd('ARC90'); s.curve('r',(0,0,0),(5,0,0),s=6,t=0,e=90)
@dr
def arcwrap(): newd('ARCWRAP'); s.curve('r',(0,0,0),(5,0,0),s=8,t=300,e=60)
@dr
def arcback(): newd('ARCBACK'); s.curve('r',(0,0,0),(5,0,0),s=6,t=90,e=0)
@dr
def ellipse(): newd('ELLIPSE'); s.curve('e',(0,0,0),(7,3,0),s=24)
@dr
def spline(): newd('SPLINE'); s.curve('p',(-8,-3,0),(-3,3,0),(2,-3,0),(7,3,0),p=4,h=6)
@dr
def layname():
    newd('LAYNAME'); s.line((-6,-4,0),(6,4,0)); s.last('o'); choose('a','h',0); s.type('Walls\n'); s.still(); print('after rename:',top()); s.out()
@dr
def layoff():
    newd('LAYOFF'); layer('Second'); s.line((-6,-4,0),(6,4,0)); s.last('o'); choose('a','s',0); print(top()); choose('a','l',1); s.key('Escape'); s.still(); print(top()); s.out()
@dr
def arcrev(): newd('ARCREV'); s.curve('r',(0,0,0),(5,0,0),s=6,t=90,e=30)
@dr
def arccross(): newd('ARCCROSS'); s.curve('r',(0,0,0),(5,0,0),s=8,t=300,e=420)
