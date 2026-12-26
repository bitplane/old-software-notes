# flip.py - the wrong way that the narrator mentions in g4: both markers moved as in stage 3, then run from "current state" instead of "initial assembled state". Nothing is saved
from win import *
import math
def at(n): os.environ["STEP"]=n
fresh(); wide(); open_("GARAGE1"); zoom(); c=math.radians(-104.8); P=(.025+.12*math.cos(c),1.7+.12*math.sin(c))
fm("pop:%s:MAngle"%S(*P),"w:.6"); dlg("Marker"); fm(F(.03,.83,-.02,0,0,0),"w:.3","k:Tab","k:Return","w:.8")
fm("pop:%s:MAngle"%S(.145,1.7),"w:.6"); dlg("Marker"); fm(F(.025,1.25,0,0,0,0),"w:.3","k:Tab","k:Return","w:.8")
at("flip"); fm("Simulation/Dynamic","w:.9"); dlg(); fm("k:Down","k:Down","w:.6","k:Return","w:.8"); dlg("Simulation"); fm(F(0,6,"0.0333d","1.0d-9","1.0d","1.0d-6"),"w:.4","k:Tab"); ok(); time.sleep(20); shot("f0"); look(); at("flipped"); fm("w:3"); shot("f1")
