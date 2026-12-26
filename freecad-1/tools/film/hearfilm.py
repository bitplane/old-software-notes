"""hearfilm.py FILM - cuts each line's sound out of the finished film, has the recogniser on this machine write it down, and compares with the script"""
import json,subprocess,sys,difflib,choose
V=json.load(open('timeline.json'))['voice']; S={}
for l,a,b,t in V: s,e=S.get(l,(1e9,0)); S[l]=(min(s,t),max(e,t+b-a))
for l,(s,e) in S.items():
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',f'{max(0,s-.3):.3f}','-to',f'{e+.3:.3f}','-i',sys.argv[1],'-vn','-ac','1','-ar','16000','work/hf.wav'],check=True)
    r=json.loads(subprocess.run(['curl','-s','-m','60','--form-string','response_format=json','--form-string','language=en','-F','file=@work/hf.wav','http://127.0.0.1:8000/v1/audio/transcriptions'],capture_output=True).stdout)['text']
    A,B=choose.clean(choose.L[l]),choose.clean(r); m=difflib.SequenceMatcher(None,A,B); print('%d:%04.1f'%divmod(s,60),l,'%.2f'%m.ratio(),[(' '.join(A[i:j]),' '.join(B[k:n])) for o,i,j,k,n in m.get_opcodes() if o!='equal'],flush=True)
