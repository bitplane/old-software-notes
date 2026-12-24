"""hear.py [FILM] [id..] - has the recogniser on this machine write down each line (from voice/, or cut out of FILM) and compares it with the script"""
import sys,subprocess,json,re,difflib,wave
import os; R=os.path.expanduser('~/tmp/home-plan-pro-film/'); f=next((a for a in sys.argv[1:] if a.endswith('.mp4')),None); ids=[a for a in sys.argv[1:] if a!=f]; V=dict(json.load(open(R+'plan/timeline.json'))['voice']) if f else {}
clean=lambda s: re.sub(r"[^a-z' ]",' ',s.lower().replace('’',"'").replace('-',' ')).split()
for q in open(R+'plan/script.txt'):
    if q[0]=='#': continue
    _,l,text,_=q.rstrip('\n').split('|'); src=f'{R}voice/{l}.wav'
    if ids and l not in ids: continue
    if f:
        with wave.open(src) as w: e=V[l]+w.getnframes()/w.getframerate()
        cut=['-ss',f'{max(0,V[l]-.3):.3f}','-to',f'{e+.3:.3f}','-i',f]
    else: cut=['-i',src]
    subprocess.run(['ffmpeg','-y','-loglevel','error',*cut,'-vn','-ac','1','-ar','16000',R+'work/hear.wav'],check=True)
    r=json.loads(subprocess.run(['curl','-s','-m','60','-F',f'file=@{R}work/hear.wav','-F','response_format=json','http://127.0.0.1:8000/v1/audio/transcriptions'],capture_output=True).stdout)['text'].strip().replace('\n',' ')
    A,B=clean(text),clean(r); m=difflib.SequenceMatcher(None,A,B); d=[(' '.join(A[i:j]),' '.join(B[k:n])) for o,i,j,k,n in m.get_opcodes() if o!='equal']; print(l,'%.2f'%m.ratio(),d or 'word for word')
