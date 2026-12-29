"""voice.py SCRIPT OUTDIR - every line of the script in the narrator's voice (shared/voice), in one go"""
import sys,wave,pathlib,json
H=pathlib.Path('~/oldcad-data/shared/voice'); sys.path.insert(0,str(H/'voicelib/python3.14/site-packages'))
from piper import PiperVoice,SynthesisConfig
src,out=sys.argv[1:3]; out=pathlib.Path(out); out.mkdir(exist_ok=True); v=PiperVoice.load(str(H/'engine'/'narrator.onnx')); L={}
seen=json.load(open(out/'seen.json')) if (out/'seen.json').exists() else {}
for l in open(src):
    if l[0]=='#' or '|' not in l: continue
    k,t=l.strip().split('|',1); f=out/(k+'.wav')
    if seen.get(k)!=t:
        with wave.open(str(f),'wb') as w: v.synthesize_wav(t,w,syn_config=SynthesisConfig(length_scale=1.12))
        seen[k]=t
    with wave.open(str(f)) as w: L[k]=w.getnframes()/w.getframerate()
json.dump(seen,open(out/'seen.json','w')); json.dump(L,open(out/'len.json','w'),indent=0); print(L,round(sum(L.values()),1))
