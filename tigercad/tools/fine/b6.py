from drv import *
def big(f):
    def g(): params(10); f()
    return g
from b3 import lin, rad, ang
J = {
 "dim-large-fraction": big(lin((0,0),(123.4567,0),(60,60))), "dim-large-sloped": big(lin((0,0),(200,150),(60,140))), "dim-large-extra-text": big(lin((0,0),(200,0),(100,60),extra="TYP")),
 "dim-large-angle": big(ang((200,0),(120,160),(180,80))), "dim-large-radius": big(rad(200,(150,120))), "dim-large-diameter": big(rad(200,(150,120),True)), "dim-large-vertical": big(lin((0,0),(0,200),(-60,100))),
}
