import os
import subprocess,wave,json
W=os.environ['FILM_WORK']; d={}
for l in open(W+'/tools/script.tsv'):
    k,t=l.rstrip('\n').split('\t',1)
    subprocess.run([os.environ['WORKSHOP']+'/shared/voice/speak',f'{W}/voice/{k}.wav',t],check=True,capture_output=True,timeout=120)
    w=wave.open(f'{W}/voice/{k}.wav'); d[k]=w.getnframes()/w.getframerate()
json.dump(d,open(W+'/voice/dur.json','w'),indent=1)
print({k:round(v,1) for k,v in d.items()}, 'total', round(sum(d.values()),1))
