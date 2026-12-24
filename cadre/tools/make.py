#!/usr/bin/python3
# make.py - write the plain test models as JSON for typein.py (N and mm unless the title says otherwise)
import json,math,os
D=os.path.dirname(os.path.abspath(__file__))
F="fix"; O="free"; ALL=[F]*6
BAR=["straight","5.04e8","6.72e10","1.512e11","6.096e10"]     # steel bar 40 wide, 60 high: A 2400, Iy 320000, Iz 720000, E 210000; JG from J=752640, G=81000
def w(name,title,nodes,sections,elements,bounds,loads,**k):
    json.dump(dict(title=title,name=name,nodes=nodes,sections=sections,elements=elements,bounds=bounds,loads=loads,**k),open(D+"/"+name+".json","w"),indent=0)
c,s=round(1000*math.cos(math.pi/6),4),500
n=[];e=[];b=[];l=[]
for i,ref in enumerate([(0,1000,0),(0,0,1500),(0,c,1000+s),(0,c,1500-s)]):
    z=500*i; a=10*(i+1); n+=[[a+1,0,0,z],[a+2,500,0,z],[a+3,1000,0,z]]
    e+=[[a+1,a+2,91+i,"Steel bar 40x60"],[a+2,a+3,91+i,"Steel bar 40x60"]]; b.append([a+1,ALL]); l.append([a+3,0,-300,0,0,0,0])
n+=[[91,0,1000,0],[92,0,0,1500],[93,0,c,1000+s],[94,0,c,1500-s]]
w("TURNED","Four equal beams turned by their reference nodes",n,{"Steel bar 40x60":BAR},e,b,l)
ROD=["pinned","1.05e8","2e9","2e9","1.5e9","0","0","0","0"]
P=[O,O,F,F,F,F]
w("TRIANGLE","Triangle of three pinned bars",[[1,0,0,0],[2,4000,0,0],[3,1000,2000,0],[99,2000,-5000,0]],{"Pinned rod":ROD},
  [[1,2,99,"Pinned rod"],[1,3,99,"Pinned rod"],[2,3,99,"Pinned rod"]],[[1,ALL],[2,[O,F,F,F,F,F]],[3,P]],[[3,3000,-10000,0,0,0,0]])
# lopsided bridge truss: bottom 1..6 at 0,2000,..10000; top 7..10 with unequal heights
n=[[i+1,2000*i,0,0] for i in range(6)]+[[7,2000,1500,0],[8,4000,2200,0],[9,6000,2000,0],[10,8000,1200,0],[99,5000,-20000,0]]
ch=[[i,i+1] for i in range(1,6)]+[[1,7],[7,8],[8,9],[9,10],[10,6]]; web=[[2,7],[7,3],[3,8],[8,4],[4,9],[9,5],[5,10]]
T={"Chord":["pinned","4.2e8","1e10","1e10","8e9","0","0","0","0"],"Web":["pinned","2.1e8","3e9","3e9","2e9","0","0","0","0"]}
w("BRIDGE","Bridge truss with pinned joints and a lopsided top",n,T,[p+[99,"Chord"] for p in ch]+[p+[99,"Web"] for p in web],
  [[1,ALL],[6,[O,F,F,F,F,F]]]+[[i,P] for i in (2,3,4,5,7,8,9,10)],[[2,0,-10000,0,0,0,0],[3,0,-10000,0,0,0,0],[4,0,-15000,0,0,0,0],[5,0,-20000,0,0,0,0]])
# frame in space: four legs of different height, a slanting table on top
n=[[1,0,0,0],[2,3000,0,0],[3,3500,0,2000],[4,0,0,1500],[5,0,2500,0],[6,3000,2000,0],[7,3500,1800,2000],[8,0,2200,1500],[90,10000,0,0],[91,0,10000,0]]
S={"Leg 50x50 tube":["straight","1.89e8","6.4e10","6.4e10","3.7e10"],"Beam 40x80 tube":["straight","2.31e8","6.1e10","1.74e11","5.5e10"]}
w("SPACE","Frame in three dimensions with four unequal legs",n,S,[[1,5,90,"Leg 50x50 tube"],[2,6,90,"Leg 50x50 tube"],[3,7,1,"Leg 50x50 tube"],[4,8,90,"Leg 50x50 tube"],
  [5,6,91,"Beam 40x80 tube"],[6,7,91,"Beam 40x80 tube"],[8,7,91,"Beam 40x80 tube"],[5,8,91,"Beam 40x80 tube"]],[[1,ALL],[2,ALL],[3,[F,F,F,O,O,O]],[4,ALL]],[[6,500,-2000,0,0,0,0],[7,0,-1000,700,0,0,0]])
A,Y,Z,J=BAR[1:]
w("PINS","Every sort of pin and a half stiff joint",[[1,0,0,0],[2,1000,0,0],[3,0,0,500],[4,1000,0,500],[5,0,0,1000],[6,1000,0,1000],[7,0,0,1500],[8,1000,0,1500],[9,0,0,2000],[10,1000,0,2000],[99,0,1000,0]],
  {"Pin z at origin":["pinned",A,Y,Z,J,"1","0","1","1"],"Pin z at axis end":["pinned",A,Y,Z,J,"1","1","1","0"],"Pin y at origin":["pinned",A,Y,Z,J,"0","1","1","1"],"Half stiff z at origin":["pinned",A,Y,Z,J,"1","0.5","1","1"],"Pinned but stiff":["pinned",A,Y,Z,J,"1","1","1","1"]},
  [[1,2,99,"Pin z at origin"],[3,4,99,"Pin z at axis end"],[5,6,99,"Pin y at origin"],[7,8,99,"Half stiff z at origin"],[9,10,99,"Pinned but stiff"]],
  [[i,ALL] for i in (1,3,5,7,9)]+[[i,[F,O,O,F,F,F]] for i in (2,4,6,8,10)],[[i,0,-1000,500,0,0,0] for i in (2,4,6,8,10)])
w("HALFPIN","Joints that are partly stiff",[[1,0,0,0],[2,1000,0,0],[3,0,0,500],[4,1000,0,500],[5,0,0,1000],[6,1000,0,1000],[7,0,0,1500],[8,1000,0,1500],[99,0,1e6,0]],
  {"Quarter":["pinned",A,Y,Z,J,"1","0.25","1","1"],"Three quarters":["pinned",A,Y,Z,J,"1","0.75","1","1"],"Quarter at both ends":["pinned",A,Y,Z,J,"1","0.25","1","0.25"],"Tenth and pin":["pinned",A,Y,Z,J,"1","0.1","1","0.6"]},
  [[1,2,99,"Quarter"],[3,4,99,"Three quarters"],[5,6,99,"Quarter at both ends"],[7,8,99,"Tenth and pin"]],
  [[i,ALL] for i in (1,3,5,7)]+[[i,[F,O,F,F,F,F]] for i in (2,4,6,8)],[[i,0,-1000,0,0,0,0] for i in (2,4,6,8)])
L="Steel bar 40x60"
w("UNIFORM","Load of 1 N per mm along a beam of 2 m",[[i+1,250*i,0,0] for i in range(9)]+[[99,0,1000,0]],{L:BAR},[[i,i+1,99,L] for i in range(1,9)],
  [[1,[F,F,F,F,O,O]],[9,[O,F,F,O,O,O]]],[[1,0,-125,0,0,0,0]]+[[i,0,-250,0,0,0,0] for i in range(2,9)]+[[9,0,-125,0,0,0,0]])
w("TAPER","Tapered beam fixed at the thick end",[[1,0,0,0],[2,1000,0,0],[99,0,1000,0]],{"Taper 4 to 1":["tapered","8e8","4e11","2e11","1e11","2e8","1e11","5e10","2.5e10"]},[[1,2,99,"Taper 4 to 1"]],[[1,ALL]],[[2,1000,-500,300,20000,0,0]])
w("SETTLE","Middle support sinks 5 mm and one end is turned",[[1,0,0,0],[2,1000,0,0],[3,2000,0,0],[4,2600,0,0],[99,0,1000,0]],{L:BAR},[[1,2,99,L],[2,3,99,L],[3,4,99,L]],
  [[1,[F,F,F,F,F,0.002]],[2,[O,-5,F,O,O,O]],[3,[O,F,F,O,O,O]]],[[4,0,0,0,0,0,0]])
w("LOADS6","Six different loads on one node",[[1,0,0,0],[2,800,0,0],[3,800,600,0],[4,800,600,400],[99,-1000,0,2000]],{L:BAR},[[1,2,99,L],[2,3,99,L],[3,4,1,L]],[[1,ALL]],[[4,110,-220,330,-44000,55000,66000],[2,0,-50,0,0,0,0]])
w("INCHES","Aluminum angle bracket in pounds and inches",[[0,0,0,0],[1,10,0,0],[2,20,0,0],[3,0,-12,0],[9999,0,100,0]],{"Bar 1 x 0.5":["straight","5.25e6","109375","437500","57200"]},
  [[0,1,9999,"Bar 1 x 0.5"],[1,2,9999,"Bar 1 x 0.5"],[3,1,9999,"Bar 1 x 0.5"]],[[0,ALL],[3,ALL]],[[2,0,-25,0,0,0,0]])
w("IDENTS","Node numbers with decimals and typed out of order",[[20,3000,0,0],[1,0,0,0],[1.5,500,400,0],[12.25,1700,900,0],[7,1100,700,0],[0.5,-300,-300,2000]],{L:BAR},
  [[7,12.25,0.5,L],[1,1.5,0.5,L],[1.5,7,0.5,L],[12.25,20,0.5,L]],[[20,ALL],[1,ALL]],[[7,0,-900,0,0,0,0]])
import sys
# ---- vibration. Masses in tonnes, so that N, mm and seconds go together
def dyn(name,title,nodes,sections,elements,bounds,mass): w(name,title,nodes,sections,elements,bounds,[],dynamic=True,mass=mass)
U="Steel bar 40x60"
dyn("ONEMASS","50 kg on the end of a beam fixed at one end",[[1,0,0,0],[2,600,0,0],[3,1200,0,0],[99,0,1000,0]],{U:BAR},[[1,2,99,U],[2,3,99,U]],[[1,ALL]],[[3,"Y",0.05,0,0,0]])
m=round(2400*7.85e-9*100,9)
dyn("VIBRATE","Steel bar of 1 m fixed at one end with its own weight",[[i+1,100*i,0,0] for i in range(11)]+[[99,0,1000,0]],{U:BAR},[[i,i+1,99,U] for i in range(1,11)],[[1,ALL]],
  [[i,"YZ",m if i<11 else m/2,0,0,0] for i in range(2,12)])
dyn("OFFSETM","A mass that hangs off to one side of its node",[[1,0,0,0],[2,800,0,0],[3,800,0,600],[99,0,1000,0]],{U:BAR},[[1,2,99,U],[2,3,99,U]],[[1,ALL]],
  [[3,"XYZxyz",0.08,300,500,900,950,-120,680],[2,"XY",0.02,0,0,0]])
# ---- practice pieces, N and mm, mild steel and softwood
def tube(b,h,t,E=205000,G=79000):   # rectangular tube b wide, h high: section numbers as CADRE wants them
    A=b*h-(b-2*t)*(h-2*t); Iz=(b*h**3-(b-2*t)*(h-2*t)**3)/12; Iy=(h*b**3-(h-2*t)*(b-2*t)**3)/12; a=(b-t)*(h-t); J=4*a*a*t/(2*(b-t+h-t))
    return A,Iy,Iz,J,["straight"]+["%.4g"%q for q in (A*E,Iy*E,Iz*E,J*G)]
def bar(b,h,E=9000,G=560):
    A=b*h; s,l=sorted((b,h)); J=l*s**3*(1/3-0.21*s/l*(1-s**4/12/l**4)); return A,h*b**3/12,b*h**3/12,J,["straight"]+["%.4g"%q for q in (A*E,h*b**3/12*E,b*h**3/12*E,J*G)]
def gantry(name,title,beam,nm):
    leg=tube(40,40,3)[4]
    w(name,title,[[1,0,0,-600],[2,0,0,600],[3,0,2200,0],[4,1200,2200,0],[5,2400,2200,0],[6,2400,0,-600],[7,2400,0,600],[99,1200,9000,0],[98,1200,0,0]],
      {nm:beam[4],"Leg tube 40x40x3":leg},[[3,4,99,nm],[4,5,99,nm],[1,3,98,"Leg tube 40x40x3"],[2,3,98,"Leg tube 40x40x3"],[6,5,98,"Leg tube 40x40x3"],[7,5,98,"Leg tube 40x40x3"]],
      [[1,[F,F,F,O,O,O]],[2,[F,F,F,O,O,O]],[6,[O,F,F,O,O,O]],[7,[O,F,F,O,O,O]]],[[4,0,-3500,0,0,0,0]])
gantry("GANTRY1","Engine gantry with a thin beam",tube(40,40,3),"Beam tube 40x40x3")
gantry("GANTRY2","Engine gantry with a deeper beam",tube(50,100,4),"Beam tube 50x100x4")
raf=bar(50,125)[4]; tie=bar(50,100)[4]; web=bar(50,75)[4]
def roof(name,title,W):
    S={"Rafter 50x125":raf,"Tie 50x100":tie}; El=[[1,2,99,"Rafter 50x125"],[2,3,99,"Rafter 50x125"],[3,4,99,"Rafter 50x125"],[4,5,99,"Rafter 50x125"]]
    if W: S["Web 50x75"]=["pinned"]+web[1:]+["0"]*4; El+=[[1,6,99,"Tie 50x100"],[6,7,99,"Tie 50x100"],[7,5,99,"Tie 50x100"],[2,6,99,"Web 50x75"],[6,3,99,"Web 50x75"],[3,7,99,"Web 50x75"],[7,4,99,"Web 50x75"]]
    else: El+=[[1,6,99,"Tie 50x100"],[6,7,99,"Tie 50x100"],[7,5,99,"Tie 50x100"]]
    p=[O,O,F,F,F,O]; Lo=[[2,0,-2700,0,0,0,0],[3,0,-2700,0,0,0,0],[4,0,-2700,0,0,0,0]]
    w(name,title,[[1,0,0,0],[2,1500,1000,0],[3,3000,2000,0],[4,4500,1000,0],[5,6000,0,0],[6,2000,0,0],[7,4000,0,0],[99,3000,-9000,0]],S,El,[[1,[F,F,F,F,F,O]],[5,[O,F,F,F,F,O]]]+[[i,p] for i in (2,3,4,6,7)],Lo)
roof("ROOF1","Barn roof with rafters and a tie under snow",0); roof("ROOF2","Barn roof truss with four webs under snow",1)
