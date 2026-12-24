# names used by all scenes
def FIT(): mark('('); key('ctrl+shift+w'); wait(.9); key('ctrl+shift+r'); wait(1.1); mark(')')   # both marks: cut out of the film
def box(p,q): key('bracketright',after=.45); exact(*p); exact(*q); wait(.35)
def solid(y,*pts):
    click(352,37,after=.35); move(385,60,.2); click(385,y,after=.7)
    for p in pts: exact(*p)
    wait(.35)
SPH,CYL,CONE,TOR=74,108,125,142
def mat(x,y,k,cy=266):
    click(x,y,after=.6); click(250,cy,after=.4)
    for c in k: key(c,after=.2)
    wait(.2); key('Return'); wait(.5)
def sweepall(x1,y,x2): move(x1,y); x('mousedown 1'); time.sleep(.1); move(x2,y,.35); x('mouseup 1'); time.sleep(.2)   # drag over the words in a field
def draw(y): click(224,37,after=.4); move(245,y,.3); click(245,y,after=.8)     # the Draw menu, flat drawing
