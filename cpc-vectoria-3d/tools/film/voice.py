#!/usr/bin/env python3
"""voice.py DIR: speak each line once (kept by its text), write DIR/lens.json"""
import sys,os,json,hashlib,wave,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import film
SAY={'Nombre de repetition.':'Nohm bruh deh raypeh teessyone.','Outil is':'Oo tee is','Eleva raises':'Ellay vah raises','Paral puts':'Pah rahl puts','affic,':'ah feek,'}
def say(t):
    for a,b in SAY.items(): t=t.replace(a,b)
    return t
d=sys.argv[1]; os.makedirs(d,exist_ok=True); L={}
for c in film.CUES:
    if 'cut' in c: continue
    w=d+'/'+hashlib.md5(say(c['words']).encode()).hexdigest()[:12]+'.wav'
    if not os.path.exists(w): print(subprocess.run(['~/oldcad-data/shared/voice/speak',w,say(c['words'])],capture_output=True,text=True,check=True).stdout.strip()[:200])
    with wave.open(w) as f: L[c['words']]=[w,f.getnframes()/f.getframerate()]
json.dump(L,open(d+'/lens.json','w'),indent=1); print(sum(v[1] for v in L.values()))
