"""cues.py - what the camera does in each shot: (when, centre x, centre y, width[, seconds]) in Atari dots; when = seconds into the shot,
or 'eN+S' = S seconds after event N of the take's log. A width of 712 shows the whole screen."""
FULL=(320,200,712)
def V(x,y,w): return (x,y,w)
ALL=(320,200,712)
def k(when,view,sec=1.1): return (when,*view,sec)
BOOK=(285,200,690); RECTWIN=(320,200,480); FRONT=(395,90,360); SIDE=(190,95,360)
CUES=[
 dict(id='01a',take='12a',cam=[k(0,ALL),k(.3,(320,200,655),3.5),k(4.6,ALL,3.5)]),
 dict(id='01b',take='12b',cam=[k(.2,(190,120,400),2.5),k(3.6,(405,95,360),2.5),k(6.6,ALL,2)]),
 dict(id='01c',cam=[k(0,ALL),k(1.5,(320,200,650),5),k(7,(320,200,712),5)],jump=1), dict(id='01d',cam=[k(1.5,(320,200,620))]),
 dict(id='02a',cam=[k(.2,(320,185,440))]), dict(id='02b',cam=[k(.2,(320,230,440)),k(3.5,(320,234,420),3.2)]), dict(id='02c',cam=[k(.2,(320,270,440)),k('e4',ALL)]),
 dict(id='03a',cam=[k(0,ALL),k('e2+.2',(320,262,580))]), dict(id='03b',cam=[k(.6,(320,262,590),3),k('e3+.5',ALL)]), dict(id='03c',cam=[k(.2,ALL),k(2.8,(260,165,520),2.5),k(5.8,ALL,2)]),
 dict(id='04a',cam=[k('e1+.5',BOOK)]), dict(id='04b',cam=[k(.2,(320,130,480)),k('e1+.3',RECTWIN),k(4.5,(320,200,445),4)]), dict(id='04c',cam=[k(.2,RECTWIN),k(3.2,(320,196,445),5.5)]),
 dict(id='04d',cam=[k(.2,(320,200,450)),k(3,(320,200,480),3),k(6.8,ALL)]), dict(id='04e',cam=[k(.3,(170,230,420)),k(3,(170,225,360),3.5)]), dict(id='04f',cam=[k(.2,ALL)]),
 dict(id='05a',cam=[k('e3+.2',BOOK),k('e7+.3',ALL)]), dict(id='05b',cam=[k('e1+.2',RECTWIN),k('e6',(170,120,420))]),
 dict(id='05c',cam=[k('e1+.2',RECTWIN),k('e6',(395,120,420))]),
 dict(id='07a',cam=[k('e3+.2',BOOK),k('e7+.3',ALL)]), dict(id='07b',cam=[k('e1+.2',RECTWIN),k('e6',SIDE)]), dict(id='07c',cam=[k(.2,(175,90,300))]),
 dict(id='08a',cam=[k('e1+.2',RECTWIN),k('e6',FRONT)]), dict(id='08b',cam=[k(1.2,(320,200,470)),k(6,(320,200,440),3.5)]), dict(id='08c',cam=[k(.1,(320,200,470)),k('e2',FRONT)]),
 dict(id='09a',cam=[k(.2,ALL),k('e3+.2',BOOK),k('e7+.3',ALL)]), dict(id='09b',cam=[k('e1',(290,90,420))]), dict(id='09c',cam=[k('e1',(175,85,230))]),
 dict(id='10a',cam=[k(.2,ALL)]), dict(id='10b',cam=[k(.2,ALL),k('e14',(240,215,520))]),
 dict(id='10c',cam=[k(.2,ALL),k('e4+.2',(330,220,420))]), dict(id='10d',cam=[k(.2,(235,190,420)),k(2.6,(250,110,360),2.5),k(5.3,ALL,2)]),
 dict(id='10e',cam=[k(.2,(470,90,360))]), dict(id='11a',cam=[k(.2,ALL),k(4.5,(300,200,640),3),k(7.7,ALL,1.8)]), dict(id='11b',cam=[k(.2,ALL),k('e1+.3',(320,200,610))]),
 dict(id='12a',cam=[k(1,(320,200,680),4),k(5.5,ALL,2.5)]),
 dict(id='12b',cam=[k(.2,(230,130,460),2.5),k(3.4,ALL,2.5)],tail=2)]
