"""takes.py N id.. - speaks each line N times, has the recogniser write each down, keeps the best in voice/ (run with the voice's python)"""
import sys,wave,subprocess,json,re,difflib,os
from piper import PiperVoice,SynthesisConfig
R=os.path.expanduser('~/tmp/home-plan-pro-film/'); v=PiperVoice.load(R+'engine/narrator.onnx'); n=int(sys.argv[1]); L={l.split('|')[1]:l.split('|')[2] for l in open(R+'plan/script.txt') if l[0]!='#'}
NUM={'2':'two','3':'three','4':'four','6':'six','8':'eight','9':'nine','12':'twelve','18':'eighteen','28':'twenty eight','30':'thirty','2010':'twenty ten','dxf':'d x f','u':'you'}
def clean(s): return ' '.join(NUM.get(w,w) for w in re.sub(r"[^a-z0-9' ]",' ',s.lower().replace('’',"'").replace('-',' ').replace("f12","f 12")).split()).split()
def hear(f):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-ac','1','-ar','16000',R+'work/t16.wav'],check=True)
    return json.loads(subprocess.run(['curl','-s','-m','60','-F',f'file=@{R}work/t16.wav','-F','response_format=json','http://127.0.0.1:8000/v1/audio/transcriptions'],capture_output=True).stdout)['text'].strip().replace('\n',' ')
for l in sys.argv[2:]:
    best=(-1,)
    for k in range(n):
        f=R+'work/take.wav'
        with wave.open(f,'wb') as w: v.synthesize_wav(L[l],w,syn_config=SynthesisConfig())
        r=hear(f); q=difflib.SequenceMatcher(None,clean(L[l]),clean(r)).ratio()
        if q>best[0]: best=(q,r,open(f,'rb').read())
        if q==1: break
    open(f'{R}voice/{l}.wav','wb').write(best[2]); print(l,'%.2f'%best[0],k+1,best[1],flush=True)
