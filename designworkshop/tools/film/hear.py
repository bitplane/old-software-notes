"""hear.py voice|FILM - the recogniser on this machine writes down each line, and this compares it with the script"""
import sys,subprocess,json,re,difflib
R=__import__('os').path.expanduser('~/tmp/designworkshop-film/'); f=sys.argv[1]; L={}
if f!='voice':
    for l,a,b,t in json.load(open(R+'plan/timeline.json'))['voice']: s,e=L.get(l,(1e9,0)); L[l]=(min(s,t),max(e,t+b-a))
clean=lambda s: re.sub(r"[^a-z0-9' ]",' ',s.lower().replace('’',"'").replace('-',' ')).split()
for q in open(R+'plan/script.txt'):
    if q[0]=='#': continue
    _,l,text,_=q.rstrip('\n').split('|')
    if sys.argv[2:] and l not in sys.argv[2:]: continue
    src=['-i',f'{R}voice/{l}.wav'] if f=='voice' else ['-ss',f'{max(0,L[l][0]-.3):.3f}','-to',f'{L[l][1]+.3:.3f}','-i',f]
    subprocess.run(['ffmpeg','-y','-loglevel','error']+src+['-vn','-ac','1','-ar','16000',R+'work/hear.wav'],check=True)
    r=subprocess.run(['curl','-s','-m','60','-F',f'file=@{R}work/hear.wav','-F','response_format=json','http://127.0.0.1:8000/v1/audio/transcriptions'],capture_output=True).stdout
    try: r=json.loads(r)['text'].strip().replace('\n',' ')
    except Exception: print(l,'no answer',r[:100]); sys.exit(1)
    A,B=clean(text),clean(r); m=difflib.SequenceMatcher(None,A,B); d=[(' '.join(A[i:j]),' '.join(B[k:n])) for o,i,j,k,n in m.get_opcodes() if o!='equal']; print(l,'%.2f'%m.ratio(),d or 'word for word',flush=True)
