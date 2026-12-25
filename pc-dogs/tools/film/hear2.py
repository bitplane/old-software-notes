"""hear2.py FILM - cuts each line's sound out of the finished film, has the recogniser already running on this machine write it down, and compares with the approved script"""
import sys,subprocess,json,re,difflib
import os; R=os.path.expanduser('~/tmp/pc-dogs-film/'); f=sys.argv[1]; sys.path.insert(0,R+"film"); import stills; tl,v,T=stills.whole_film(); L={}
for l,a,b,t in v: s,e=L.get(l,(1e9,0)); L[l]=(min(s,t),max(e,t+b-a))
sys.path.insert(0,R); from hear import clean
for q in open(R+'plan/script.txt'):
    if q[0]=='#': continue
    _,l,text,_=q.rstrip('\n').split('|'); s,e=L[l]; subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',f'{max(0,s-.35):.3f}','-to',f'{e+.35:.3f}','-i',f,'-vn','-ac','1','-ar','16000',R+'work/hear.wav'],check=True)
    raw=subprocess.run(['curl','-s','-m','60','-F',f'file=@{R}work/hear.wav','-F','response_format=json','http://127.0.0.1:8000/v1/audio/transcriptions'],capture_output=True).stdout
    r=json.loads(raw)['text'].strip().replace('\n',' '); A,B=clean(text),clean(r); m=difflib.SequenceMatcher(None,A,B); d=[(' '.join(A[i:j]),' '.join(B[k:n])) for o,i,j,k,n in m.get_opcodes() if o!='equal']; print(l,'%.2f'%m.ratio(),d or 'word for word',flush=True)
