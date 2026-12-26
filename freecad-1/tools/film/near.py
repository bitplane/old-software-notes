# near.py - two stills for the film: the drawing with the door shut, and a zoom on the top of the door and the board while the pictures go from 1 to 18 one at a time
from win import *
def at(n): os.environ["STEP"]=n
fresh(); wide(); open_("GARAGE1"); zoom(); anim(); frame(1); fm("1394,588","w:.6","mv:1300,740","w:1"); shot("n0"); at("shut"); time.sleep(3); at("x")
fresh(); wide(); open_("GARAGE2"); zoom(); shot("n1"); fm("View/Zoom In","w:.4","drag:%s:%s:%s"%(S(-.35,1.75),S(.1,2.1),S(.45,2.35)),"w:1"); shot("n2")
anim(); frame(1); shot("n3"); at("top"); time.sleep(1); [frame(i) for i in (6,10,14,18)]; at("near"); time.sleep(4); shot("n4"); at("nearplay"); play_=lambda: fm(PLAY,"w:.4",PLAY,"w:14"); play_(); fm(STOP,"w:.3",STOP,"w:.4"); at("y")
