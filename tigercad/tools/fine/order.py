import sys,os,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import tgcread
o={"line":0,"arc":1,"text":2,"dimension":3}
import collections
for p in sorted(glob.glob(sys.argv[1]+"/*.tgc")):
    e=tgcread.read(p)["elements"]; k=[o[x["type"]] for x in e]
    if k!=sorted(k): print("not grouped",p,k)
    for x in e:
        if "region" in x:
            # ends of boundary pieces: every point must occur twice
            c=collections.Counter()
            import math
            for b in x["region"]["boundary"]:
                if b["type"]=="line": q=[b["line"][:2],b["line"][2:]]
                else: q=[(b["centre"][0]+b["radius"]*math.cos(math.radians(a)),b["centre"][1]+b["radius"]*math.sin(math.radians(a))) for a in (b["from_deg"],b["from_deg"]+b["sweep_deg"])]
                for t in q: c[tuple(round(v,3)+0.0 for v in t)]+=1
            if set(c.values())!={2}: print("open loop",p,c)
