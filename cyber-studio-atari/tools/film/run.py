import sys,time,json,os,wave
exec(open(os.path.dirname(os.path.abspath(__file__))+'/film.py').read())
import importlib.util
exec(open(H+'/lines.py').read())
ids=[l[0] for l in LINES]
a=ids.index(sys.argv[2]) if len(sys.argv)>2 else 0
b=ids.index(sys.argv[3]) if len(sys.argv)>3 else len(ids)-1
if a==0:
    d.home(); m(330,200,.5); d.press(); time.sleep(1.5)
times=[]
def voice(i):
    p=f'{W}/voice/{i}.wav'
    if not os.path.exists(p): return 0
    with wave.open(p) as w: return w.getnframes()/w.getframerate()
for i,fn,text in LINES[a:b+1]:
    f0=frames() if rec else 0; t0=time.time()
    if rec: time.sleep(.35)
    globals()[fn]()
    fa=frames() if rec else 0; used=time.time()-t0
    if rec: time.sleep(max(.3, voice(i)+.9-used))
    d.shot('r_'+i)
    f1=frames() if rec else 0
    times.append((i,f0,fa,f1,round(used,2),round(time.time()-t0,2)))
    print(times[-1],flush=True)
    json.dump(times,open(f'{W}/run/times_{ids[a]}.json','w'))
