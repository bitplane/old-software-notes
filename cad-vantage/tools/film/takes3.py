"""takes3.py N [ids] - speaks every line N times, keeps where each sentence starts, and asks the transcriber which take is clearest. The best goes to voice/ID.wav; sentence starts go to voice/phrases.json"""
import array,difflib,json,os,re,subprocess,sys,wave
from piper import PiperVoice,SynthesisConfig
W=os.environ['HOME']+'/tmp/cad-vantage-film/'; v=PiperVoice.load(W+'engine/narrator.onnx'); N=int(sys.argv[1]); ids=sys.argv[2:]
SAY=dict(e1=[('centred','centered')]); SLOW=dict(b5=1.05,b6=1.05,d1=1.05,d3=1.05,e4=1.05,e5=1.04,g3=1.05,e3=1.03,f4=1.03,f5=1.03)
J=W+'voice/phrases.json'; out=json.load(open(J)) if os.path.exists(J) else {}
NUM={'twenty':'20','at a hundred':'at 100','a hundred and eighty':'180','fifty, forty two':'5042','five degrees':'5 degrees','thirty':'30','sixty':'60','forty five':'45','ninety':'90','nineteen 90 two':'1992','eight units':'8 units','centred':'centered','centre':'center','grey':'gray','minus 90':'-90'}
def norm(s):
    s=s.lower()
    for a,b in NUM.items(): s=s.replace(a,b)
    return re.sub(r'[^a-z0-9]','',s)
for l in open(W+'plan/script.txt'):
    if l[0]=='#': continue
    i,t=l.split('|')[1:3]
    if ids and i not in ids: continue
    say=t
    for a,b in SAY.get(i,[]): say=say.replace(a,b)
    best=None
    for k in range(N):
        c=[x.audio_int16_array for x in v.synthesize(say,syn_config=SynthesisConfig(length_scale=SLOW.get(i,1)))]; f=f'{W}voice/takes/{i}-{k}.wav'
        with wave.open(f,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(22050); [w.writeframes(x.tobytes()) for x in c]
        h=' '.join(subprocess.run(['curl','-s','-m','60','--form','file=@'+f,'--form-string','response_format=text','http://127.0.0.1:8000/v1/audio/transcriptions'],capture_output=True,text=True).stdout.split())
        p=[0]
        for x in c: p.append(round(p[-1]+len(x)/22050,3))
        s=difflib.SequenceMatcher(None,norm(t),norm(h),autojunk=False).ratio()
        if best is None or s>best[0]: best=(s,k,h,p)
        if s>.995: break
    s,k,h,p=best; os.replace(f'{W}voice/takes/{i}-{k}.wav',f'{W}voice/{i}.wav'); out[i]=p; json.dump(out,open(J,'w')); print(f'{i} {s:.3f} {p} {h}',flush=True)
