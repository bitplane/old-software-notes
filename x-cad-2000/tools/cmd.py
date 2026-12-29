#!/usr/bin/python3 -I
# cmd.py DISPLAY FILE : types each line of FILE into X-CAD's console, Return after it. "!shot NAME", "!sleep N", "!raw TEXT" (no Return), "!key K"
import os, subprocess, sys, time
D=":"+str(int(sys.argv[1])); W=os.path.dirname(os.path.abspath(__file__))
if D in(":0",":1"): sys.exit("no")
os.environ["DISPLAY"]=D
SP=.17
K=dict(zip(' `-=[]\\;\',./','space grave minus equal bracketleft bracketright backslash semicolon apostrophe comma period slash'.split()))
S=dict(zip('~!@#$%^&*()_+{}|:"<>?','`1234567890-=[]\\;\',./'))
def x(*a): subprocess.run(["xdotool",*map(str,a)],check=True,timeout=30)
def key(k,sh=False):
    if sh: x("keydown","Shift_L"); time.sleep(.04)
    x("keydown",k); time.sleep(.045); x("keyup",k)
    if sh: x("keyup","Shift_L")
    time.sleep(.03)
def typ(t):
    for c in t:
        if c in S: key(K.get(S[c],S[c]),True)
        else: key(K.get(c,c.lower()),c.isupper())
        if c==" ": time.sleep(SP)
        elif c==':': time.sleep(.35)
for l in open(sys.argv[2]).read().split('\n'):
    if not l or l.startswith('#'): continue
    if l.startswith('!'):
        c,_,a=l[1:].partition(' ')
        if c=='shot': time.sleep(.8); subprocess.run(["import","-window","root",f"{W}/shots/{a}.png"],check=True)
        elif c=='sleep': time.sleep(float(a))
        elif c=='raw': typ(a)
        elif c=='key': key(a); time.sleep(.4)
        continue
    SP=.7 if "dimension" in l else .45 if ("symbol" in l or "viewport" in l or "layer" in l) else .17
    typ(l); key("Return"); time.sleep(.7)
