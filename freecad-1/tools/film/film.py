# film.py [STAGE] - the whole film's work, in order, at the speed of a hand (HAND=1). at("b1") marks where the work for a line of the script begins.
# Stages: 1 draw, 2 first try, 3 move the hinge, 4 second try, 5 the answer. Starting at 2 or later opens what the stage before saved.
from win import *
import sys,math
first=int(sys.argv[1]) if len(sys.argv)>1 else 1; last=int(sys.argv[2]) if len(sys.argv)>2 else 5
T0=0; STEP_="0.0333d"
def at(n):
    os.environ["STEP"]=n
    print("%-6s %6.1f"%(n,time.time()-T0),flush=True)
def cancel(): fm("1110,305","w:.7")
fresh(); wide(); T0=time.time()
if first==1:
    at("b1"); new(); zoom(); part(); fm("Draw/Rectangle","w:.3","drag:%s:%s"%(S(0,0),S(.4,2.1)),"w:.4","pop:%s:Edit"%S(.2,1.05),"w:.6"); dlg("Dialog")
    at("b2"); fm(F(0,0,0,.05,2.13),"shot:q_b2","k:Tab","w:.3"); ok()
    at("b3"); extrude(-2.44,0); shot("q_b3")
    at("c1"); fmk((.025,1.5),(0,0),(0,0,0)); fmk((.025,1.5),(0,0),(.025,.45,0)); fmk((.025,1.5),(0,0),(.025,1.85,0)); shot("q_c1")
    at("c2"); block(-1,.4,.06,1.31,0,.02); fmk((-.97,.75),(-1,.4),(.03,.03,-.02)); fmk((-.97,.75),(-1,.4),(.03,1.28,-.02)); shot("q_c2")
    at("c4"); block(.6,.9,.06,1.175,.04,.06); fmk((.63,1.2),(.6,.9),(.03,.03,-.06)); fmk((.63,1.2),(.6,.9),(.03,1.145,-.06)); shot("q_c4")
    at("c5"); amk(.025,1.70); amk(.85,1.10); shot("q_c5")
    at("d1"); joint("RevoluteZ",(-.97,1.68),(.135,1.70)); joint("RevoluteZ",(-.97,.43),(.135,.45)); joint("RevoluteZ",(.63,2.045),(.135,1.85)); joint("RevoluteZ",(.63,.93),(.95,1.10)); shot("q_d1")
    at("d2"); motion("RotationalZ",(-.5,1.69)); fm("t:0.0d","k:Tab","t:30.0d","w:.4","shot:q_d2","k:Tab"); ok()
    at("e1"); block(0,0,2.4,2.44,.1,.2,a=(1.2,.3),b=(2.2,2.3)); block(0,2.18,.05,.26,-2.44,0,a=(1.2,2.0),b=(1.6,2.3)); block(-5.6,-.05,8,.05,-2.6,.2,a=(-3,-1),b=(-1.5,-.5)); shot("q_e1")
    at("e2"); block(-5.5,.3,4.2,.6,-2.1,-.4,a=(-5,.3),b=(-1.5,.9)); block(-4.9,.9,2.4,.55,-2.1,-.4,a=(-4.5,1),b=(-2.5,1.5))
    for x in(-2.15,-4.65): part(); shape("Circle",(x,.3,0,.3,.3),(x,-.9),(x+.3,-.6),at=(x+.05,-.85)); extrude(-.6,-.4)
    shot("q_e2"); at("e3")
    for i in range(10): density(i,500)
    shot("q_e3"); save("GARAGE0")
else:
    open_({2:"GARAGE0",3:"GARAGE1",4:"GARAGE2",5:"GARAGE2"}[first]); zoom()
def sim_(end,down,wait,name):   # Dynamic: choose the state from the list, then the times
    fm("Simulation/Dynamic","w:.9"); dlg(); fm(*["k:Down"]*down,"w:.6","shot:%sa"%name,"k:Return","w:.8"); dlg("Simulation"); fm(F(0,end,STEP_,"1.0d-9","1.0d","1.0d-6"),"w:.4","shot:%sb"%name,"k:Tab"); ok(); time.sleep(wait); shot(name)
def play(t): fm(PLAY,"w:.4",PLAY,"w:%s"%t)
def stop(): fm(STOP,"w:.3",STOP,"w:.4")
if first<=2<=last:
    at("e4"); sim_(.5,2,6,"q_e4"); look(); shot("q_e4c"); save("GARAGEG")
    at("e5"); nograv()
    at("f1"); sim_(3.5,1,12,"q_f1"); look(); save("GARAGE1")
    at("f2"); anim(); play(8.5); stop()
    at("f4"); frame(54); shot("q_f4"); at("f5"); frame(93); shot("q_f5"); time.sleep(1); fm("1394,588","w:.6")
if first<=3<=last:
    at("g1"); look(); c=math.radians(-91.9 if first<3 else -104.8); P=(.025+.12*math.cos(c),1.7+.12*math.sin(c))
    at("g2"); fm("pop:%s:MAngle"%S(*P),"w:.6"); dlg("Marker"); fm(F(.03,.83,-.02,0,0,0),"w:.3","shot:q_g2","k:Tab","k:Return","w:.8")
    at("g3"); fm("pop:%s:MAngle"%S(.145,1.7),"w:.6"); dlg("Marker"); fm(F(.025,1.25,0,0,0,0),"w:.3","k:Tab","k:Return","w:.8","shot:q_g3")
    at("g4"); sim_(6,1,20,"q_g4"); look(); save("GARAGE2")
DLG="Position Part"
if first<=4<=last:
    at("h1"); anim(); play(13.5); stop(); at("h2"); frame(181); shot("q_h2"); time.sleep(1); fm("1394,588","w:.6")
    at("i1"); look(); fm("Simulation/Plot/2","w:1.5","dn:617,365","w:.4","mv:625,374","mv:627,383","w:.2","up:627,383","w:1","772,207","w:.3","772,221","w:.5","shot:q_i1a","527,588","w:1","drag:640,346:400,440:210,502","w:.6","shot:q_i1")
    at("i2"); anim(); frame(99); shot("q_i2a"); fm("pop:%s:Angle"%S(*onpose(57.22,-1.1583,1.1443)),"w:.9","shot:q_i2"); print(fm("dlg")); at("i3"); time.sleep(3); cancel(); shot("q_i3")
if first<=5<=last:
    at("j1"); anim(); play(1); look(); fm("View/Tilt Rotate World","w:1.2")
    turn("712,403","716,403","722,403","729,403","737,403","745,403","752,403"); turn("712,403","712,406","712,410","712,414","712,419","712,423"); shot("q_j1"); at("j2"); time.sleep(50); at("end")
