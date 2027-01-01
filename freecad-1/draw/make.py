#!/usr/bin/env python3
# make.py NAME ... - in the box, freeCAD 1 running on :532: makes the drawings NAME and saves them as c:\new\NAME.asm
import sys
from mk import *
def start(): fresh()
def rect_(ox,oy,lx,ly,rot=0,z0=0,z1=.4,p=XY,view=None):
    if view: fm("View/"+view,"w:.5")
    part(p); rect(ox,oy,lx,ly,rot); extrude(z0,z1)
def circ(cx,cy,rx,ry=None,rot=0): shape("Circle" if ry is None else "Ellipse",(cx,cy,rot,rx,rx if ry is None else ry),(1.4,1.4),(1.8,1.7),at=(1.42,1.55))
def block(**k):
    a=dict(ox=.5,oy=.25,lx=1.25,ly=.75); a.update(k); start(); new(); rect_(**a)
def RECTNEG(): block(ox=-2.5,oy=-1.5)
def RECTFRAC(): block(ox=.123456789,oy=.000123,lx=1.000001,ly=.333333333333,z1=.142857142857)
def ZDOWN(): block(z0=0,z1=-.4)
def ZREV(): block(z0=.4,z1=0)
def ZFLAT(): block(z0=.2,z1=.2)
def BIG(): block(ox=-150,oy=-75,lx=300,ly=150,z1=100)
def TINY(): block(ox=0,oy=0,lx=.001,ly=.002,z1=.0005)
def RECTMIRR(): block(lx=-1.25)
def RECTTURN(): block(rot=-150)
def RECTDRAG(): start(); new(); part(); fm("Draw/Rectangle","w:.3","drag:%s:%s"%(S(.5,.25),S(1.75,1)),"w:.5"); extrude(0,.4)
def CIRCLE0(): start(); new(); part(); circ(0,0,.6); extrude(0,.4)
def CIRCLER(): start(); new(); part(); circ(1,.8,.3); extrude(0,.4)
def ELLIPSE0(): start(); new(); part(); circ(1,.8,.9,.4); extrude(0,.4)
def CIRCLEXZ(): start(); new(); fm("View/X right Z down","w:.5"); part(XZ); circ(1,.8,.6); extrude(0,.4)
def ELLIPSEYZ(): start(); new(); fm("View/Y up Z left","w:.5"); part(YZ); circ(1,.8,.9,.4,30); extrude(0,.4)
# places
def placed(name,pos,ang=(0,0,0)): start(); open_("RECT","work"); partpos((.7,.8),pos,ang)
def MOVEX(): placed("",(1,0,0))
def MOVENEG(): placed("",(-1.5,-.75,-2))
def ROTX(): placed("",(0,0,0),(30,0,0))
def ROTY(): placed("",(0,0,0),(0,30,0))
def ROTZ(): placed("",(0,0,0),(0,0,30))
def ROTBIG(): placed("",(0,0,0),(180,-90,270))
def DIRPOS():
    start(); open_("RECT","work"); fm("pop:%s:Direction"%S(.7,.8),"w:.6"); dlg("Part"); fm(F(1,.5,.25,1,1,0,0,0,1),"k:Tab"); ok()
def vel(v,w): start(); open_("RECT","work"); velocity((.7,.8),v,w)
def VELLIN(): vel((1,2,3),(0,0,0))
def VELANG(): vel((0,0,0),(10,20,30))
def VELNEG(): vel((-1.25,0,0),(0,0,-720))
# names and several parts
def named(a,p):
    start(); new(a); part(XY,p); rect(.5,.25,1.25,.75); extrude(0,.4)
def ACCENT(): named("Grue à flèche €","Bärenarm Öse ß")
def LONGNAME(): named("L"+"ongname"*18,"P"+"art"*40)
def NAMES():
    named("Crane","Boom")
    fm("Select/Assembly/0"); plane(XY); fm("Insert/Marker","w:.5"); dlg(); fm("t:Pivot"); ok()
    fm(S(.7,.8),"w:.3","Insert/Marker","w:.5"); dlg(); fm("t:Lug"); ok()
    fm("Kinematic/Joint/RevoluteZ","w:.2","drag:%s:%s:%s"%(S(0,0),S(.25,.12),S(.5,.25)),"w:.6"); dlg(); fm("t:Hinge","k:Return","w:.7")
    fm("Kinematic/Motion/RotationalZ","w:.2",S(.25,.125),"w:.6"); dlg(); fm("t:Winch","k:Return","w:.7"); dlg(); fm("t:0.0d","k:Tab","t:90.0d","k:Tab"); ok()
def TWOPARTS():
    block(); part(); circ(-1,.5,.4); extrude(0,.2)
def SAMETWICE():
    block(); part(); rect(.5,.25,1.25,.75); extrude(0,.4)
def PLANES3():
    block(); fm("View/X right Z down","w:.5"); part(XZ); rect(-1.75,.25,.75,.5); extrude(0,.2)
    fm("View/Y up Z left","w:.5"); part(YZ); circ(-1,-1,.4); extrude(0,.3); fm("View/X right Y up","w:.5")
def MANY():
    start(); new()
    for j in range(4):
        for i in range(5):
            part(); x,y=-3+.75*i,-1.5+.5*j
            if (i+j)%5==4: circ(x+.2,y+.15,.15)
            else: rect(x,y,.5,.3,3*(i+j))
            extrude(0,.1+.05*i)
            print("part",j*5+i+1,flush=True)

# markers, joints, forces. The base files are the earlier set in c:\work
A,B,M=(0,0),(.6,.35),(.3,.175)
def base(n="JBASE"): start(); open_(n,"work")
def amk(pos,ang=(0,0,0),p=XY): base("RECT"); amarker(p,pos,ang)
def MARKPOS(): amk((.25,.75,0))
def MARKX(): amk((.25,.75,0),(90,0,0))
def MARKY(): amk((.25,.75,0),(0,45,0))
def MARKNEG(): amk((-1,-.5,.25),(0,0,-135))
def MARKSIDE():
    base("RECT"); fm("View/X right Z down","w:.5","420,374","w:.4","shot:ms1","Insert/Marker","w:.5","shot:ms2"); dlg(); ok(); shot("ms3")
def MARKCIRC():
    base("CIRCLE"); fm(S(1.15,.95),"w:.4","Insert/Marker","w:.5"); dlg(); ok()
def MARKMANY():
    base("RECT")
    for x,y in((-1,-1),(-.5,-1),(0,-1),(.5,-1),(1,-1),(1.5,-1)): amarker(XY,(x,y,0),(0,0,30*(x+1)))
def MARKCUT(): base(); fm(S(.6,.35),"w:.4","Edit/Cut","w:1")
def JREVREV(): base(); joint("RevoluteZ",B,A)
def two():
    block(); part(); rect(-1.5,.25,1,.5); extrude(0,.4)
    fmarker((.7,.8),(.5,.25),(.125,.375,0)); fmarker((-1.3,.6),(-1.5,.25),(.875,.25,0))
def TWOMARK(): two()
def J2PARTS(): two(); joint("RevoluteZ",(.625,.625),(-.625,.5))
def CHAIN():
    start(); new(); part(); rect(.25,-.125,1,.25); extrude(0,.1); density(0,100)
    part(); rect(1.75,-.125,1,.25); extrude(0,.1); density(1,100)
    save("CHAINTMP"); start(); open_("CHAINTMP"); amarker(XY,(0,0,0))
    fmarker((.55,.08),(.25,-.125),(.125,.125,0)); fmarker((.95,.08),(.25,-.125),(.875,.125,0)); fmarker((2.4,.08),(1.75,-.125),(.125,.125,0))
    joint("RevoluteZ",(0,0),(.375,0)); joint("RevoluteZ",(1.125,0),(1.875,0))
def mot(src,kind,c,s):
    base(src); motion(kind,M); fm("t:"+d(c),"k:Tab","t:"+d(s),"k:Tab"); ok()
def MROT30(): mot("JREV","RotationalZ",30,0)
def MROTSL(): mot("JREV","RotationalZ",30,90)
def MROTNEG(): mot("JREV","RotationalZ",0,-90)
def MTRA(): mot("JTRA","TranslationalZ",.1,.2)
def spring(kind,vals,a=A,b=B): joint("SpringDamper",a,b,"Dynamic/%s/"%kind); dlg("Spring"); fm(F(*vals),"k:Tab"); ok()
def FSPRING60(): base(); spring("Force",(12,.5,60,4))
def FSPRREV(): base(); spring("Force",(12,.5,30,4),B,A)
def TSPRNEG(): base(); spring("Torque",(-12,-45,30,4))
def SPRING2P(): two(); spring("Force",(0,1,100,0),(.625,.625),(-.625,.5))
def FGENC(): base(); joint("General",A,B,"Dynamic/Force/"); dlg("Force"); fm("t:-7.0d","k:Tab","t:0.0d","k:Tab"); ok()
def dens(src,v): base(src); density(0,v)
def CIRCDENS(): dens("CIRCLE",1000)
def ELLDENS(): dens("ELLIPSE",1000)
def DENS15(): dens("RECT",1.5)
def MASSROT(): base("RECT"); usermass(0,1,.5,.2, 1,1,0, 0,0,1, 3, 1,2,3); fm("k:Tab","w:.3"); ok()
def grav(*v):
    base("RECT"); fm("Dynamic/Gravity","w:.6"); dlg("Gravity")
    if v: fm("k:Tab","k:Tab","k:Tab","w:.2","t:"+d(v[0]),"k:Tab","t:"+d(v[1]),"k:Tab","t:"+d(v[2]),"k:Tab","w:.2")
    ok()
def GRAVZERO(): grav(0,0,0)
def GRAVDEF(): grav()
# simulations and exports
def simulate(kind,t0,t1,h,tol="1.0d-6",downs=2):
    fm("Simulation/"+kind,"w:.7"); dlg(); fm(*["k:Down"]*downs,"w:.2","k:Return","w:.8"); dlg("Simulation"); fm(F(t0,t1,h,"1.0d-9","1.0d",tol),"w:.2","k:Tab"); ok(); time.sleep(4); fm("180,129","w:.5")
def FREEFALL(): base("RECT"); velocity((.7,.8),(2,3,0),(0,0,90)); density(0,10); simulate("Dynamic",0,1,.1)
def sm(src,kind,t0,t1,h,**k): start(); open_(src); simulate(kind,t0,t1,h,**k)
def DOUBLE(): sm("CHAIN","Dynamic",0,1,.05)
def SWING25(): sm("JREVG","Dynamic",0,1,.25)
def SWINGLATE(): sm("JREVG","Dynamic",.5,1.5,.25)
def SWINGTOL(): sm("JREVG","Dynamic",0,1,.25,tol="1.0d-3")
def SWINGCUR(): sm("SWING","Dynamic",0,.5,.25,downs=3)
def SPRQUASI(): sm("FSPRING","QuasiStatic",0,1,.5)
def MOTSIM(): sm("MROTSL","Dynamic",0,1,.25)
def MTRASIM(): sm("MTRA","Dynamic",0,1,.25)
def ANIM():
    start(); open_("SWING","work"); fm("Simulation/Animation","w:1.5","shot:anim0","d:1128,138","w:.3","t:3","k:Return","w:.5","d:1128,161","w:.3","t:8","k:Return","w:.5","d:1406,108","w:.3","t:5","k:Return","w:.5","1390,162","w:.7","1410,186","w:.7","shot:anim1","1320,155","w:.5","1320,155","w:1","shot:anim2","1421,57","w:1","shot:anim3")
def export(n,idx,cols=3):
    start(); open_(n); fm("Simulation/Plot/%d"%idx,"w:1.5","dn:617,365","w:.4","mv:625,374","mv:627,383","w:.3","up:627,383","w:1.2"); dlg("Plotting Dialog")
    fm("620,129","w:.3",*["cc:660,%d"%(219+13*i) for i in range(cols)],"w:.3","cc:660,219","w:.4","shot:x1_"+n,"529,591","w:1.2","shot:x2_"+n)
    fm("dn:617,365","w:.4","mv:625,374","mv:627,401","w:.3","up:627,401","w:1.5","t:c:\\new\\%s.txt"%n,"w:.3","k:Return","w:1.5","shot:x3_"+n)
    print("export",n,os.path.exists(H+"pfx/drive_c/new/%s.txt"%n),flush=True)
def reopen(names):
    for n in names:
        try:
            start(); open_(n); fm("w:.6")
            if n=="BIG": fm(*["View/Zoom Out","w:.6"]*6)
            if n=="MIXED": fm("View/Zoom Out","w:.6")
            if n=="TINY": fm(*["View/Zoom In","w:.6","drag:375,395:455,339","w:1.2"]*3)
            fm("w:.4","shot:ref_"+n); print("opened",n,fm("dlg"),flush=True)
        except BaseException as e: print("FAILED open",n,str(e)[-150:],flush=True); shot("fail_"+n)
def MIXED():
    start(); new("Mixed")
    part(XY,"Arm"); rect(.25,-.125,1,.25); extrude(0,.1);
    part(XY,"Wheel"); circ(2,.5,.3); extrude(0,.2);
    part(XY,"Bob"); circ(1,-1,.5,.25); extrude(-.1,.1);
    density(0,100); density(1,200); density(2,50); save("MIXEDTMP"); start(); open_("MIXEDTMP"); amarker(XY,(0,0,0))
    fmarker((.55,.08),(.25,-.125),(.125,.125,0)); fmarker((.95,.08),(.25,-.125),(.875,.125,0)); fmarker((1.1,-1.05),(1,-1))
    joint("RevoluteZ",(0,0),(.375,0)); motion("RotationalZ",(.19,0)); fm("t:0.0d","k:Tab","t:90.0d","k:Tab"); ok()
    joint("SpringDamper",(1.125,0),(1,-1),"Dynamic/Force/"); dlg("Spring"); fm(F(0,.5,200,10),"k:Tab"); ok()
    shot("mixed0"); simulate("Dynamic",0,1,.1)
def ZDOWNDENS(): start(); open_("ZDOWN"); density(0,1000)
def run(names):
    for n in names:
        try:
            globals()[n](); save(n); print("ok",n,flush=True)
        except BaseException as e: print("FAILED",n,str(e)[-200:],flush=True); shot("fail_"+n)
if __name__=="__main__": run(sys.argv[1:])
