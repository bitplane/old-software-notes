#!/usr/bin/python3 -I
# typein.py MODEL.json [STOP] - type a whole model into CADRE's forms with the keyboard and mouse, save it, solve it and save the results
# STOP: nodes, elements, bounds, loads, model = stop when that form or the main window is reached
import sys,json,subprocess,os,time
E={**os.environ,"DISPLAY":":536"}; H=os.path.expanduser("~/work/cadre/s/")
HAND=bool(os.environ.get("HAND"))   # HAND=1: about as fast as a practised person, to measure a film
buf=[]
def flush():
    global buf
    if buf: subprocess.run(["xdotool"]+buf,env=E,check=True); buf=[]
def click(x,y,n=1): buf.extend(["mousemove",str(x),str(y),"sleep","0.45" if HAND else "0.08","click"]+(["--repeat","2","--delay","80"] if n==2 else [])+["1","sleep","0.3" if HAND else "0.15"])
def wipe(x,y): click(x,y); buf.extend(["key","--repeat","16","--delay","12","BackSpace","key","--repeat","16","--delay","12","Delete","sleep","0.05"])
def key(*k):
    for q in k: buf.extend(["key",q,"sleep","0.2" if HAND else "0.08"])
def text(s): flush(); subprocess.run(["xdotool","type","--delay","110" if HAND else ("300" if any(ord(c)>127 for c in str(s)) else "18"),"--",str(s)],env=E,check=True)
def nap(t): buf.extend(["sleep",str(t)])
def settle(t=0.8): nap(t); flush(); subprocess.run([H+"settle","20"],env=E)
def shot(n): flush(); subprocess.run([H+"shot",n],env=E)
def fields(v,last=False):
    for i,q in enumerate(v):
        text(q)
        if i<len(v)-1 or last: key("Return")
def fmt(v): return repr(v) if isinstance(v,float) else str(v)
def ok(x,y): click(x,y); settle(); key("Return"); settle(1)
M=json.load(open(sys.argv[1])); stop=sys.argv[2] if len(sys.argv)>2 else ""
t0=time.time(); W=os.path.expanduser("~/work/cadre/pfx/drive_c/work/")+M["name"]; old=os.path.exists(W+".FEM"); oldr=os.path.exists(W+".DTA")
def mark(s): print("%-9s %5.1f s"%(s,time.time()-t0)); 
def done(s): 
    mark(s)
    if stop==s: flush(); sys.exit()
if stop!="from-elements":
    if not os.environ.get("READY"): key("ctrl+n"); settle(1); None   # READY=1: the form for the title is open already
    if M.get("fromopen"): key("Return"); settle(1)
    text(M["title"]); key("Tab"); key("Home","shift+End"); text(M["name"]); click(322,523); settle(); key("Return"); settle(1); done("nodes")
    for i,n in enumerate(M["nodes"]): fields(map(fmt,n) if 0 else [fmt(q) for q in n],last=i<len(M["nodes"])-1); nap(.25)
    shot("form-nodes"); ok(215,505); done("elements")
TY={"straight":0,"tapered":1,"pinned":2}; defs=[]
if stop=="from-elements": wipe(300,172)
for i,(o,a,r,s) in enumerate(M["elements"]):
    if i: click(640,644); nap(.45); flush()
    sec=M["sections"][s]; new=s not in defs
    fields([o,a,r],last=True)
    if new:
        if sec[0]!="straight":
            nap(.3); click(212,246); nap(.5); key(*(["Down"]*TY[sec[0]]+["Return"])); nap(.4); wipe(160,480)
        fields([fmt(q) for q in sec[1:]]); shot("form-elem-"+sec[0])
        for nm in M.get("spare",[]) + ([] if s.startswith("!") else [s]):
            if nm in defs: continue
            click(637,386); settle(.6); text(nm); key("Return"); settle(.5); defs.append(nm)
    else:
        click(783,386); nap(.7); click(250,450+13*defs.index(s)); nap(.4)
shot("form-elements"); ok(93,644); done("bounds")
Y=[233,285,335,387,438,488]
for i,(n,b) in enumerate(M["bounds"]):
    if i: click(589,614); nap(.4)
    wipe(145,222); text(n)
    for y,v in zip(Y,b):
        if v=="fix": click(698,y)
        elif v!="free": click(645,y); nap(.2); wipe(478,y); text(fmt(v))
shot("form-bounds"); ok(176,614); 
if M.get("dynamic"):
    click(343,415); shot("form-operation"); click(520,476); settle(1); done("mass")
    X=dict(zip("XYZxyz",(256,317,378,443,507,567)))
    for i,m in enumerate(M["mass"]):
        if i: click(585,619); nap(.45)
        wipe(126,208); text(m[0]); key("Tab"); nap(.3)
        for q in m[1]: click(X[q],246)
        for y,v in zip((340,386,431,475),m[2:6]):
            if v: wipe(400,y); text(fmt(v))
        for y,v in zip((361,407,451),m[6:9]): wipe(661,y); text(fmt(v))
    shot("form-mass"); ok(153,619)
else:
    click(520,476); settle(1); done("loads")
    for i,l in enumerate(M["loads"]): fields([fmt(q) for q in l],last=i<len(M["loads"])-1); nap(.35)
    shot("form-loads"); ok(221,595)
done("model")
key("ctrl+s"); settle(1); click(262,314,2); settle(.5); click(268,435,2); settle(.5); shot("save"); click(597,501); settle(1); key("Return") if old else None; settle(.5); shot(M["name"]+"-plain")
key("alt+s"); nap(.3); key("v" if M.get("dynamic") else "d"); settle(1.2); key("Return"); settle(2); shot(M["name"]+"-solved"); mark("solved")
key("ctrl+v"); settle(1.2); shot("saveres"); click(597,501); settle(1); key("Return") if oldr else None; settle(.5); mark("saved")
for x in (".FEM",".DTA"): print(x, "saved" if os.path.exists(W+x) and os.path.getmtime(W+x)>t0 else "NOT SAVED")
