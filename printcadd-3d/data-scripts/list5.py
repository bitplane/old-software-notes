def dimset():
    font2('STANDARD'); s.scale('t','t',1,1); s.scale('d','s',1,1)
def dim(k): s.cad('d'); s.key(k); s.still(); s.at((0,5,0),(-6,-2,0),(6,2,0)); s.still(); s.out()
@dr
def dimh(): newd('DIMH'); dimset(); dim('h')
@dr
def dima():
    newd('DIMA'); dimset(); dim('a')
@dr
def dimarrow():
    newd('DIMARROW'); dimset(); s.cad('d'); s.key('t'); s.still(); s.key('h'); s.still(); s.out(); dim('h'); s.cad('d'); s.key('t'); s.still(); s.key('a'); s.still(); s.out()
@dr
def numbers(): newd('NUMBERS'); s.line((-7.125,-0.001,0),(3.333,2.5,-4.75),(0.0625,-6,12.345)); s.last('o')
@dr
def huge(): newd('HUGE',area=100000,grid_=1000); rect((-40000,-30000,0),(40000,30000,0))
@dr
def tiny(): newd('TINY',unit='" .0001',area=0.1,grid_=0.001); rect((-0.03,-0.02,0),(0.03,0.02,0))
