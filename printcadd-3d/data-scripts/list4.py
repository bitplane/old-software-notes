def box(): rect((-4,-3,0),(4,3,0)); s.thick((0,-3,0),3)
@dr
def box_(): newd('BOX'); box()
@dr
def prism():
    newd('PRISM'); s.shape('t',(-6,-4,0),(0,-4,0),(-3,2,0)); s.cad('s','e'); s.snap((-3,-4,0)); print('e:',top()); s.at((0,0,0),(2,1,4)); s.still(); s.out()
@dr
def frustum():
    newd('FRUSTUM'); s.curve('r',(0,0,0),(5,0,0),s=8,t=0,e=360); s.curve('r',(0,0,4),(2,0,4),s=8,t=0,e=360); s.cad('s','j'); s.snap((5,0,0)); print('j:',top()); s.snap((2,0,4)); print('j2:',top()); s.still(); s.out()
def rev(edge,n,ang,a,b):
    s.cad('s','r'); s.still(); s.key('s'); s.still(); s.type(f'{n}\n'); s.still(); s.key('e'); s.still(); s.type(f'{ang}\n'); s.still(); s.key('c'); s.still(); s.snap(edge); s.at(a,b); s.still(30,.8); s.out()
@dr
def ball(): newd('BALL'); s.curve('r',(0,0,0),(5,0,0),s=8,t=270,e=90); rev((5,0,0),12,360,(0,-1,0),(0,1,0))
@dr
def torus(): newd('TORUS'); s.curve('r',(7,0,0),(9,0,0),s=24,t=0,e=360); rev((9,0,0),24,360,(0,-1,0),(0,1,0))
@dr
def text1(): newd('TEXT1'); words1('l','Ab1',(-6,-2,0))
@dr
def textbig(): newd('TEXTBIG'); words1('l','Ab1',(-6,-2,0),size=4)
@dr
def textbold(): newd('TEXTBOLD'); words1('l','Ab1',(-6,-2,0),font='BOLD')
@dr
def textfast(): newd('TEXTFAST'); words1('l','Ab1',(-6,-2,0),font='FAST')
@dr
def textslnt(): newd('TEXTSLNT'); words1('e','Ab1',(-6,-4,0),(6,5,0))
@dr
def textlong(): newd('TEXTLONG'); words1('c','The quick brown fox jumps over the lazy dog 0123456789',(0,0,0),size=.4)
@dr
def textsym(): newd('TEXTSYM'); words1('l','#&@%?!=+/',(-10,0,0),size=1.5)
