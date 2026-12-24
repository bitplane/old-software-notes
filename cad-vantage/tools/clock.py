click((50,466)); x('type','D'); nap(2)
x('mousemove',380,16); x('click','--repeat',2,'--delay',80,1); nap(1); AREA=(450,600)
import cv; cv.AREA=AREA
t0=time.time(); LOG=[]
def step(n): LOG.append((n,round(time.time()-t0,1)))
val('plotscale',10)
val('linewidth',2.5); color('linecolor',4,3); circle((65,50),(105,50)); step('rim: width, colour, circle')
val('linewidth',0); circle((65,50),(102,50)); step('inner circle'); 
color('linecolor',0,5); val('linewidth',1); line((65,81),(65,86)); step('hour mark'); shot('w1','1024x768+0+0')
pick((64,80),(66,87)); step('select')
for i in range(11):
    edit('copy'); at(65,50); edit('rotate'); at(65,50); nap(.2); sel(30); key('Return'); nap(.3); edit('paste'); at(65,50); step(f'round {i+1}')
    if i==0: shot('w2','1024x768+0+0')
edit('clear'); shot('w3','1024x768+0+0')
opt('font'); typ('Times New Roman'); key('Tab'); typ('Bold'); key('Tab'); typ('48'); key('Return'); nap(.3); opt('just'); click(RAD['h'][1]); click(RAD['v'][1]); click(OKB['just']); step('font and centring')
for p,s in (((65,71),'12'),((90,47.5),'3'),((65,24),'6'),((40,47.5),'9')): text(p,s)
step('four numbers')
val('linewidth',2); line((65,50),(49,59)); val('linewidth',1.2); line((65,50),(82,72)); step('two hands')
val('linewidth',0); color('linecolor',0,1); line((65,50),(65,18)); val('linewidth',3); circle((65,50),(66.5,50)); step('second hand and boss')
menu('view',84); nap(.5); saveas('P1CLOCK.DWG'); step('zoom extents and save'); shot('w4','1024x768+0+0'); dump('P1CLOCK.DWG')
for a,b in zip(LOG,LOG[1:]): print(b[0],round(b[1]-a[1],1))
print('all',LOG[-1])
