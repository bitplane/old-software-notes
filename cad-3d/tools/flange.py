# flange.py - practice piece 1 at hand speed: a pipe flange with a neck, a bore and four bolt holes
import math; T0=time.time()
def say(s): print(f'{time.time()-T0:6.1f} s  {s}',flush=True)
idle(make=True); upd(); say('all four windows follow')
menu('Generate','Spin'); alt('g',4); alt('s'); shot('f1'); say('spin tool, grid and snap on')
segs(24,32); pts((48,72),(72,72),(80,0),(160,0),(160,-40),(48,-40),w=.8); shot('f2'); alt('d',2); name('FLANGE'); say('flange outline spun, 24 segments'); shot('f3')
bolts=[]
menu('Generate','Extrude'); alt('s'); alt('a'); idle()
def ngon(cx,cy,r,n=8): return [(cx+r*math.cos(math.pi/n+2*math.pi*-i/n),cy+r*math.sin(math.pi/n+2*math.pi*-i/n)) for i in range(n)]
import cad; cad.CY=218
for i,(x,y) in enumerate(((120,0),(0,120),(-120,0),(0,-120))):
    extrude('BOLT%d'%(i+1),*ngon(x,y,14),shade=5,col=2); say('bolt %d'%(i+1))
shot('f4')
saveall('FLANGE0.3D'); say('saved')
# then, one after the other: join(0,1,'Subtract','FLANGE1'); join(0,3,'Subtract','FLANGE2'); join(0,1,'Subtract','FLANGE3'); join(0,1,'Subtract','FLANGE')
