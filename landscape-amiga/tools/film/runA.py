# runA.py AMIGADIR RECDIR STEP... [+ STEP...] : steps before '+' just run; steps after it are recorded (appended)
import sys,json,time; sys.path.insert(0,sys.argv[1]); import g, take
try: g.POS[:]=json.load(open(g.W+'/pos.json'))
except Exception: pass
R=sys.argv[2]; names=sys.argv[3:]
if '+' not in names: names=['+']+names
for name in names:
    if name=='+':
        g.rec(R)
        try: g.EV.extend(json.load(open(R+'/events.json')))
        except Exception: pass
        continue
    t=time.time(); n=len(g.EV); name,_,arg=name.partition(':'); getattr(take,name)(*[int(v) for v in arg.split(',') if v]); g.dump(); g.view(name,g.settle(hold=.4)); json.dump(g.POS,open(g.W+'/pos.json','w'))
    print(name,round(time.time()-t),'s',len(g.EV)-n,'frames',flush=True)
