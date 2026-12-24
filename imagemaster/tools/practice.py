"""practice.py [speed] - a short practice drawing made only through studio.py: gradients, filled curves, an airbrush, fading lines and three effects; saves SYS:practice.pmbc.
Run on the emulator machine with the emulator started (./up 1). Prints how long each step took."""
import math,random,sys,time
from studio import *
awake(1); s=Studio(speed=float(sys.argv[1]) if len(sys.argv)>1 else 1.0); T0=t0=time.time(); r=random.Random(3)
def lap(n):
    global t0; print(f'{time.time()-T0:6.1f} {time.time()-t0:6.1f}  {n}',flush=True); t0=time.time(); grab().crop((OX,OY,752,572)).save(f'{D}/shots/practice-{n.replace(" ","-")}.png')
CREAM=(244,232,206)
try:
    s.new(640,512,(70,80,120)); lap('new picture')
    s.paint(); s.gradient([(100,(36,44,104)),(120,(236,166,120))]); s.fillmode('vertical',('smooth',)); s.fillarea('rectangle',[(0,0),(639,380)]); lap('sky')
    s.pen(6,(50,80,60)); s.fillmode('colour'); s.fillarea('spline',[(0,360),(150,330),(330,360),(500,325),(639,350),(639,511),(0,511)]); lap('ground')
    s.pen(6,CREAM); s.fillarea('spline',[(290,300),(284,360),(270,425),(300,442),(350,442),(380,422),(364,350),(352,300)]); lap('stem')
    s.airbrush(30,(120,104,128)); s.draw('freehand',[(362,330),(366,360),(374,400),(372,425)],[(300,336),(330,340),(356,334)]); lap('stem shade')
    s.gradient([(130,(120,14,34)),(160,(255,150,90))]); s.fillmode('radial',('smooth',),hot=(12,9))
    s.fillarea('spline',[(200,310),(212,240),(268,192),(330,178),(395,195),(442,245),(454,310),(400,325),(325,332),(250,325)]); lap('cap')
    s.pen(6,CREAM); s.fillmode('colour'); s.fillarea('oval',[(280,235),(302,252)],[(345,215),(372,232)],[(400,262),(416,276)],[(330,284),(350,297)],[(240,285),(254,296)]); lap('spots')
    s.airbrush(24,(70,16,40)); s.draw('freehand',[(436,304),(400,314),(330,320),(262,314)]); lap('cap shade')
    s.brush(5,5,(120,170,90)); s.drawmode('brush',('auto fade','fade out'))
    s.draw('freehand',*[[(x+math.sin(k/3+x)*k*.6,y-k*3) for k in range(0,12+r.randrange(8),2)] for x,y in[(r.randrange(20,620),r.randrange(430,500)) for _ in range(18)] if not 240<x<400]); lap('grass')      # not across the stem
    s.main(); s.effect('Special F/x','Asterize','oval',[(520,90),(560,122)],sets=['Four Star']); lap('star')
    s.effect('Special F/x','Fire','freehand',[(90,440),(110,436),(130,441)],sets=['Torch']); lap('fire')
    s.effect('Special F/x','Oil Brushed','rectangle',[(0,320),(639,511)]); lap('oil on the ground')
    print('saved in',s.save('SYS:practice.pmbc'),'s'); lap('save')
except Problem as e: print('PROBLEM',e); grab().crop((OX,OY,752,572)).save(D+'/shots/problem.png')
finally: s.close(); awake(0)
