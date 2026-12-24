#!/usr/bin/python3
# ideas/make.py - first and second tries for film subjects, only worked out with our own program, not typed into CADRE
import sys,os; sys.argv=['x']; exec(open(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/make.py').read().split('# ---- practice pieces')[0].split('L="Steel bar 40x60"')[0]); src=open(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/make.py').read()
exec('def tube'+src.split('def tube')[1].split('def gantry')[0]); D=os.path.dirname(os.path.abspath(__file__))
def dyn(name,title,nodes,sections,elements,bounds,mass): w(name,title,nodes,sections,elements,bounds,[],dynamic=True,mass=mass)
# footbridge: one of two timber beams 75 x 200, 6 m, four people (3000 N) on it, 2 sides -> 1500 N at three places; then with a post and rods underneath
B=bar(75,200); r=["pinned",str(round(113*205000)),"1e7","1e7","1e7","0","0","0","0"]; po=bar(75,75)
n=[[1,0,0,0],[2,1500,0,0],[3,3000,0,0],[4,4500,0,0],[5,6000,0,0]]; e=[[i,i+1,99,"Beam 75x200"] for i in range(1,5)]; b=[[1,[F,F,F,F,F,O]],[5,[O,F,F,F,F,O]]]; l=[[i,0,-1500,0,0,0,0] for i in (2,3,4)]
w("FOOT1","Footbridge",n+[[99,3000,9000,0]],{"Beam 75x200":B[4]},e,b,l)
w("FOOT2","Footbridge with a post and rods below",n+[[6,3000,-600,0],[99,3000,9000,0]],{"Beam 75x200":B[4],"Rod 12":r,"Post":po[4]},e+[[1,6,99,"Rod 12"],[6,5,99,"Rod 12"],[6,3,1,"Post"]],b,l)
# shelf bracket: flat steel 30 x 5 standing on edge? first lying flat (weak way), then with a strut
S=bar(30,5,205000,79000); n=[[1,0,0,0],[2,150,0,0],[3,300,0,0],[4,0,-250,0]]
w("SHELF1","Shelf bracket",n[:3]+[[99,0,1000,0]],{"Flat 30x5":S[4]},[[1,2,99,"Flat 30x5"],[2,3,99,"Flat 30x5"]],[[1,ALL]],[[2,0,-150,0,0,0,0],[3,0,-75,0,0,0,0]])
w("SHELF2","Shelf bracket with a strut",n+[[5,125,-125,0],[99,0,1000,0]],{"Flat 30x5":S[4]},[[1,2,99,"Flat 30x5"],[2,3,99,"Flat 30x5"],[4,5,99,"Flat 30x5"],[5,3,99,"Flat 30x5"]],[[1,ALL],[4,ALL]],[[2,0,-150,0,0,0,0],[3,0,-75,0,0,0,0]])
# fan on a wall arm: 60 kg fan on two arms (30 kg each) of 40x40x3, 450 out; motor 1450 a minute = 24.2 Hz; then with a strut
T=tube(40,40,3)
n=[[1,0,0,0],[2,225,0,0],[3,450,0,0]]
dyn("FAN1","Arm for a fan",n+[[99,0,9000,0]],{"T":T[4]},[[1,2,99,"T"],[2,3,99,"T"]],[[1,ALL]],[[3,"Y",0.03,0,0,0]])
dyn("FAN2","Arm for a fan with a strut",n+[[4,0,-350,0],[99,0,9000,0]],{"T":T[4]},[[1,2,99,"T"],[2,3,99,"T"],[4,3,99,"T"]],[[1,ALL],[4,ALL]],[[3,"Y",0.03,0,0,0]])
print("beam 75x200 W",75*200**2/6,"flat W",30*25/6,"tube W",T[2]/20)
