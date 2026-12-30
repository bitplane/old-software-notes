import subprocess, wave, json, sys, os
W=sys.argv[1]; only=sys.argv[2:]
try: d=json.load(open(W+'/voice.json'))
except Exception: d={}
for l in open(W+'/script.txt'):
    if l.startswith('#') or not l.strip(): continue
    i,view,t=l.rstrip('\n').split('|')
    if i in d and d[i][2]==t and i not in only: d[i][1]=view; continue
    p='%s/voice/%s.wav'%(W,i)
    r=subprocess.run([os.environ['OLDCAD']+'/shared/voice/speak',p,t],capture_output=True,text=True,timeout=200)
    if r.returncode: sys.exit(r.stderr)
    w=wave.open(p); d[i]=[w.getnframes()/w.getframerate(),view,t]
    json.dump(d,open(W+'/voice.json','w'),indent=1)
json.dump(d,open(W+'/voice.json','w'),indent=1)
print({k:round(v[0],1) for k,v in d.items()}, round(sum(v[0] for v in d.values())))
