@dr
def linered(): newd('LINERED'); pen1('c','e'); s.line((-6,-4,0),(6,4,0)); s.last('o'); pen1('c','o')
@dr
def linedash(): newd('LINEDASH'); pen1('s','b'); s.line((-6,-4,0),(6,4,0)); s.last('o'); pen1('s','a')
@dr
def linez(): newd('LINEZ'); s.line((-6,-4,0),(6,4,5)); s.last('o')
@dr
def lineloos(): newd('LINELOOS'); s.line((-6,-4,0),(6,4,0))
@dr
def linelay2(): newd('LINELAY2'); layer('Second'); s.line((-6,-4,0),(6,4,0)); s.last('o')
@dr
def rect_(): newd('RECT'); rect()
@dr
def rectfill(): newd('RECTFILL'); pen1('f','b'); rect(); pen1('f','e')
@dr
def rectpat(): newd('RECTPAT'); pen1('y','c'); rect(); pen1('y','a')
@dr
def rectbg(): newd('RECTBG'); pen1('y','c'); pen1('b','c'); rect(); pen1('y','a'); pen1('b','a')
@dr
def rectz(): newd('RECTZ'); rect((-6,-4,3),(6,4,3))
@dr
def order1(): newd('ORDER1'); rect((-6,-4,0),(2,2,0)); pen1('f','b'); rect((-2,-2,0),(6,4,0)); pen1('f','e')
@dr
def order2(): newd('ORDER2'); pen1('f','b'); rect((-2,-2,0),(6,4,0)); pen1('f','e'); rect((-6,-4,0),(2,2,0))
@dr
def tri(): newd('TRI'); s.shape('t',(-6,-4,0),(6,-4,0),(0,5,0))
