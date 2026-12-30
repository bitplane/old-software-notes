"""Rehearse by hand: do.py SHOT|- CMD...   c X Y, r X Y, m X Y, k KEY.., t TEXT, l TEXT, s N, d X1 Y1 X2 Y2, w (settle), p NAME (shot now)"""
import sys,time; from xscreen import *
def click(x,y,b=1):
    move(x-9,y-7); time.sleep(.12); move(x-2,y-1); time.sleep(.12); move(x,y); time.sleep(.35); button(b,1); time.sleep(.16); button(b,0); time.sleep(.5)
def typ(t):
    for ch in t: press(ch); time.sleep(.05)
for a in sys.argv[2:]:
    v,_,r=a.partition(" ")
    if v in "cr": click(*map(int,r.split()),1 if v=="c" else 3)
    elif v in "CR":
        q=list(map(float,r.split()))
        for i in range(0,len(q),2): click(round(620.4+8.69*q[i]),round(399.5-8.69*q[i+1]),1 if v=="C" else 3)
    elif v=="M": q=list(map(float,r.split())); move(round(620.4+8.69*q[0]),round(399.5-8.69*q[1])); time.sleep(.3)
    elif v=="2":
        x,y=map(int,r.split()); move(x-5,y); time.sleep(.1); move(x,y); time.sleep(.3)
        for i in (1,2): button(1,1); time.sleep(.05); button(1,0); time.sleep(.06)
        time.sleep(.4)
    elif v=="m": move(*map(int,r.split())); time.sleep(.3)
    elif v=="k": [ (press(k),time.sleep(.15)) for k in r.split()]
    elif v=="t": typ(r)
    elif v=="l": typ(r); time.sleep(.15); press("Return")
    elif v=="s": time.sleep(float(r))
    elif v=="w": settle()
    elif v=="p": save(f"{W0}/shots/{r}.png")
    elif v=="d":
        a1=list(map(int,r.split())); move(*a1[:2]); time.sleep(.2); button(1,1); time.sleep(.2)
        for i in range(1,11): move(a1[0]+(a1[2]-a1[0])*i/10,a1[1]+(a1[3]-a1[1])*i/10); time.sleep(.05)
        button(1,0)
    settle(.25,5)
if sys.argv[1]!="-": settle(); save(f"{W0}/shots/{sys.argv[1]}.png")
