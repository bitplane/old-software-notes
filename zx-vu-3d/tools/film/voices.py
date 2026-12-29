import subprocess, wave, json, sys
W='~/work/zx-vu-3d'
d={}
for l in open(W+'/script.txt'):
    if l.startswith('#') or not l.strip(): continue
    i,view,t=l.rstrip('\n').split('|')
    p='%s/voice/%s.wav'%(W,i)
    r=subprocess.run(['~/oldcad-data/shared/voice/speak',p,t],capture_output=True,text=True,timeout=200)
    if r.returncode: sys.exit(r.stderr)
    w=wave.open(p); d[i]=(w.getnframes()/w.getframerate(),view,t)
    if i=='a01': print(r.stdout)
json.dump(d,open(W+'/voice.json','w'),indent=1)
print({k:round(v[0],1) for k,v in d.items()}, sum(v[0] for v in d.values()))
