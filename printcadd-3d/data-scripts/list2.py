def opened(f):
    s.group(f,add=[(0,-4,0)]); s.still()
def turn(ang,a,b):
    opened('r'); s.wait('ngle'); s.key('r'); s.still(); s.type(f'{ang}\n'); s.still(); s.key('c'); s.still(); s.at(a,b); s.still(); s.out()
@dr
def rectmove(): newd('RECTMOVE'); rect(); opened('m'); s.at((0,0,0),(2,1,0)); s.still(); s.out()
@dr
def rectturn(): newd('RECTTURN'); rect(); turn(30,(0,0,0),(0,0,1))
@dr
def recttip(): newd('RECTTIP'); rect(); turn(60,(0,0,0),(1,0,0))
@dr
def rectcopy(): newd('RECTCOPY'); rect(); opened('p'); s.at((0,0,0),(1,2,3)); s.still(); s.out()
@dr
def rectbig():
    newd('RECTBIG'); rect(); opened('s'); print('scale:',top()); s.type('1.5\n'); s.still(); print('then:',top()); s.at((0,0,0)); s.still(); s.out()
@dr
def rectcol():
    newd('RECTCOL'); rect(); opened('h'); print('colr:',top()); shot('col'); s.key('c'); s.still(); print('then:',top()); s.out()
@dr
def rectopen():
    newd('RECTOPEN'); rect(); opened('o'); print('open:',top()); s.out()
@dr
def linedel():
    newd('LINEDEL'); s.line((-6,-4,0),(6,4,0)); s.last('o'); s.group('d',add=[(-6,-4,0)]); s.still(); print('del:',top()); s.out()
