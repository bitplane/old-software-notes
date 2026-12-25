"""hear.py FILM - the recogniser on this machine writes down each line of the film, compared with the script"""
import sys,subprocess,json,re,difflib
f=sys.argv[1]; L={}
for l,a,b,t in json.load(open('timeline.json'))['voice']: l=l.split('.')[0]; s,e=L.get(l,(1e9,0)); L[l]=(min(s,t),max(e,t+b-a))
clean=lambda s: re.sub(r"[^a-z0-9' ]",' ',s.lower().replace('’',"'").replace('-',' ')).split()
for q in open('plan/script.txt'):
    if q[0]=='#': continue
    _,l,text,_=q.rstrip('\n').split('|'); s,e=L[l]
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',f'{max(0,s-.3):.3f}','-to',f'{e+.2:.3f}','-i',f,'-vn','-ac','1','-ar','16000','work/hear.wav'],check=True)
    r=json.loads(subprocess.run(['curl','-s','-m','60','-F','file=@work/hear.wav','--form-string','response_format=json','http://127.0.0.1:8000/v1/audio/transcriptions'],capture_output=True).stdout)['text'].strip().replace('\n',' ')
    A,B=clean(text),clean(r); m=difflib.SequenceMatcher(None,A,B); d=[(' '.join(A[i:j]),' '.join(B[k:n])) for o,i,j,k,n in m.get_opcodes() if o!='equal']; print(l,'%.2f'%m.ratio(),d or 'word for word',flush=True)
