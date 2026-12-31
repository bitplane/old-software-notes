# check.py : read every file of fine/ and hold it against the program's own DXF and ASCII exports
import sys,os,re,math
sys.path.insert(0,"rd"); import read_vcad as R
F=sys.argv[1]; K=0.0393700012; ok=bad=0; note=[]
def dxf(p):
    t=[x.strip() for x in open(p,"rb").read().decode("mac_roman").replace("\r\n","\n").replace("\r","\n").split("\n")]
    i=t.index("ENTITIES")+1; out=[]; cur=None
    for a,b in zip(t[i::2],t[i+1::2]):
        if a=="0": cur={"t":b}; out.append(cur)
        elif cur is not None: cur.setdefault(a,b)
    return out
for f in sorted(os.listdir(F)):
    if not f.endswith(".vcad"): continue
    n=f[:-5]; o=[x for x in R.objects(open(f"{F}/{f}","rb").read()) if x["type"]!="symbol definition"]
    top=[x for x in o if "in_symbol" not in x]
    p=f"{F}/{n}.dxf"; K={"millimetre":.0393700012,"metre":39.3700012,"inch":1,"foot":12,"foot as inch":12,"centimetre":0}[R.header(R.data_fork(open(f"{F}/{f}","rb").read()))["unit"]]
    if not K: print("DXF",n,"centimetres: the program writes 0 everywhere", set(x.get("10") for x in (dxf(p) if os.path.exists(p) else []))); continue
    if os.path.exists(p):
        e=dxf(p); err=[]
        L=[x for x in top if x["type"]=="line"]; T=[x for x in top if x["type"]=="text"]
        el=[(float(x["10"])/K,float(x["20"])/K,float(x["11"])/K,float(x["21"])/K) for x in e if x["t"]=="LINE"]
        for x in L:
            q=(x["x"],x["y"],x["x"]+x["a"],x["y"]+x["b"]); tol=1e-3+1e-5*max(map(abs,q))
            if not any(all(abs(u-v)<tol for u,v in zip(q,w)) or all(abs(u-v)<tol for u,v in zip(q,w[2:]+w[:2])) for w in el): err.append(("line",q))
        for x in top:
            if x["type"] in("circle","arc"):
                c=[y for y in e if y["t"]==("CIRCLE" if x["type"]=="circle" else "ARC") and abs(float(y["10"])/K-x["x"])<.01 and abs(float(y["40"])/K-x["a"])<.01]
                if x["type"]=="arc":
                    a,b=math.degrees(x["angle1"])%360,math.degrees(x["angle2"])%360
                    if x["clockwise"]: a,b=b,a
                    c=[y for y in c if abs((float(y["50"])-a+180)%360-180)<.01 and abs((float(y["51"])-b+180)%360-180)<.01]
                if not c: err.append((x["type"],x["x"],x["a"]))
        tx=[y.get("1","") for y in e if y["t"]=="TEXT"]
        for x in T:
            if x["text"] not in tx: err.append(("text",x["text"],tx[:3]))
        if err: bad+=1; print("DXF",n,len(err),err[:2])
        else: ok+=1
print("dxf agrees",ok,"differs",bad); ok=bad=0
for f in sorted(os.listdir(F)):
    if not f.endswith(".versalink.txt"): continue
    n=f[:-14]; t=open(f"{F}/{f}","rb").read().decode("mac_roman").replace("\r","\n")
    cl=len(re.findall(r"^CL:",t,re.M)); o=[x for x in R.objects(open(f"{F}/{n}.vcad","rb").read())]
    top=[x for x in o if "in_symbol" not in x and x["type"]!="symbol definition"]
    lv=[int(x) for x in re.findall(r"^LV: *(\d+)",t,re.M)]; sc=[int(x) for x in re.findall(r"^SC: *(\d+)",t,re.M)]; ins=re.findall(r"^IN: *(\S+) +(\S+)",t,re.M)
    pts=[(float(a),float(b)) for a,b in ins]
    miss=[x for x in top if not any(abs(a-x["x"])<1e-3 and abs(b-x["y"])<1e-3 for a,b in pts)]
    if miss: bad+=1; print("TXT",n,"native",len(top),"CL",cl,[(x["type"],x["x"],x["y"]) for x in miss[:2]],pts[:2])
    else: ok+=1
print("ascii agrees",ok,"differs",bad)
