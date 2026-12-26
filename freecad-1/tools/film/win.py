# win.py - the main window wide, 16:9, in the upper left corner, by dragging its title and its corner as a person would. After this the menus sit at OX,OY
import os
os.environ["OX"]="-112"; os.environ["OY"]="-113"
import mk
from mk import *
def wide():
    fm("drag:300,129:250,80:192,16","w:.6","drag:628,512:900,650:1200,760:1438,808","w:1")
def zoom():
    mk.Z=80.0; mk.O=(621,254); fm("View/Zoom In","w:.4","drag:%s:%s:%s"%(S(-5.9,-1.7),S(-2,.5),S(2.5,2.5)),"w:.8"); mk.O=(970,465); mk.Z=152.3
def block(x,y,w,h,z0,z1,at=None,rot=0,a=None,b=None):   # a part that is one box: drag it out roughly, then type its place and size
    part(); a=a or (x,y); b=b or (x+max(w,.2),y+max(h,.2)); shape("Rectangle",(x,y,rot,w,h),a,b); extrude(z0,z1)
def look(): fm("180,16","w:.5")
def fmk(face,corner,pos,axis=(.05,.0)):   # marker on the face under `face`; it appears at `corner` with its axes along the box; then its place is typed
    fm(S(*face),"w:.3","Insert/Marker","w:.5"); dlg(); ok()
    if any(pos): fm("pop:%s:MAngle"%S(corner[0]+axis[0],corner[1]+axis[1]),"w:.5"); dlg("Marker"); fm(F(*pos,0,0,0),"k:Tab"); ok()
def amk(x,y):
    fm("Select/Assembly/0"); plane(XY); fm("Insert/Marker","w:.5"); dlg(); ok(); fm("pop:%s:MAngle"%S(.06,0),"w:.4"); dlg("Marker"); fm(F(x,y,0,0,0,0),"k:Tab"); ok()
def nograv(): fm("Dynamic/Gravity","w:.6"); dlg("Gravity"); fm("k:Tab","k:Tab","k:Tab","w:.2","t:0.0d","k:Tab","t:0.0d","k:Tab","t:0.0d","k:Tab"); ok()
def run(end,step,wait,first=True):   # first: from the places as drawn; else from the shut door that it put together before
    fm("Simulation/Dynamic","w:.9"); dlg(); fm("k:Down",*([] if not first else ["k:Down"]),"w:.4","shot:list%d"%first,"k:Return","w:.8"); dlg("Simulation"); fm(F(0,end,step,"1.0d-9","1.0d","1.0d-6"),"k:Tab"); ok(); time.sleep(wait)
import math as _m
def onpose(q,x,y,px=.025,py=.8):
    c,s=_m.cos(_m.radians(q)),_m.sin(_m.radians(q)); return x+px*c+py*s,y-px*s+py*c
def anim():
    fm("Simulation/Animation","w:1.2","drag:1050,54:1040,300:1020,592","w:.6")
CUR,PLAY,STOP,STEP,DIRN="1091,645","1290,645","1290,669","1290,693","1352,693"
def frame(n): fm(CUR,"w:.4","k:End shift+Home","t:%d"%n,"k:Return","w:.8")
def turn(p,*q):   # take hold of one of the two black squares and move it
    fm("dn:%s"%p,*["mv:%s"%v for v in q],"up:%s"%q[-1],"w:.6")
