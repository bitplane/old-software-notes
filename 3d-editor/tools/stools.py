#!/usr/bin/env python3
"""stools.py - the practice piece: four stools under a workbench, at the speed of a normal hand (SPEED=1). 1 unit is 5 mm.
Prints how long each step takes. Pictures: shots/st-*.png"""
import os; os.environ.setdefault('SPEED','1')
import sys,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import make; from make import *; from ed import plane,paint
T0=t=time.time()
def step(n,pic=None):
    global t
    print(f'{n:34} {time.time()-t:6.1f} s',flush=True)
    if pic: shot('st-'+pic)
    t=time.time()
def hexagon(r,depth,top):
    "seven clicks, then the circle button: six sides, closed"
    nosel(); tool("extrude"); go("w:.6"); click(445,372); go("w:.8"); pt(-100,0); go("w:.6")
    for p in ((-100,0),(-50,100),(50,100),(100,0),(50,-100),(-50,-100),(-100,50)): pt(*p)
    click(457,401); click(487,401)
    if top: click(191,374)
    click(375,376); go(f'u:{depth}'); click(555,375); go('w:.8')
base(); step('open the empty scene')
newobject('Leg'); hexagon(100,130,False); step('leg: outline, circle, extrude','leg'); scale(0.04,1,0.04); view('iso'); step('leg made thin','leg2')
newobject('Stool')
for x,z in ((-20,-20),(20,-20),(20,20),(-20,20)): put(1,x,0,z)
step('four legs placed','legs')
hexagon(100,6,True); scale(0.3,1,0.3); move(0,130,0); paint(1); step('seat','seat')
edit(0)
for x,z in ((-90,-30),(-30,30),(30,-30),(90,30)): put(2,x,0,z)
step('four stools placed','stools')
nosel(); tool('plane')
for p,q in zip(((206,395),(206,369),(353,369),(353,395)),((-160,150,-70),(-160,150,70),(160,150,70),(160,150,-70))): coords(*p,*q)
paint(2); step('bench top','top')
plane((-160,126,-70),(-160,150,-70),(160,150,-70),(160,126,-70)); paint(2); step('front rail'); view('xy'); step('front view','front')
save('stools1'); step('save')
edit(1); sel(0); shot('st-legsel'); scale(0.04,0.85,0.04); step('legs shortened, once','short')
edit(2); sel(4); move(0,111,0); step('seat lowered','seat2')
edit(0); view('xy'); step('back to the whole','front2'); view('iso'); step('isometric','iso'); view('persp'); tool('viewer'); coords(265,392,20,25,-6000); step('turn the viewer','persp')
save('stools2'); step('save'); print(f'all together {time.time()-T0:.0f} s')
