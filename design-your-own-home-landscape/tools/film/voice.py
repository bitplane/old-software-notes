import subprocess,wave,concurrent.futures as c,json
d='~/work/dyoh-land/film/'
L=[l.rstrip('\n').split('|') for l in open(d+'lines.txt') if '|' in l]
def f(l):
    o=d+'v%s.wav'%l[0]; r=subprocess.run(['~/oldcad-data/shared/voice/speak',o,l[1]],capture_output=True,text=True)
    w=wave.open(o); return l[0],w.getnframes()/w.getframerate()
with c.ThreadPoolExecutor(6) as e: r=dict(e.map(f,L))
json.dump(r,open(d+'len.json','w')); print(r, sum(r.values()))
