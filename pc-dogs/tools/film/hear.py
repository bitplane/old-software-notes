"""hear.py [ID...] - on the laptop: has the recogniser on this machine write down every take, and ranks them against the script. Writes work/heard.json and work/takes.json (the best take of each line)"""
import difflib,glob,json,os,re,subprocess,sys,wave
L={q.split('|')[1]:q.split('|')[2] for q in open('plan/script.txt') if q[0]!='#'}
U='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); TT='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def num(n): return U[n] if n<20 else (TT[n//10]+(' '+U[n%10] if n%10 else '')) if n<100 else num(n//100)+' hundred'+(' and '+num(n%100) if n%100 else '')
def clean(s):
    s=s.replace('1988','nineteen eighty eight').replace('4.5','four and a half').replace('7.5','seven and a half').replace('.35','thirty five hundredths')
    s=s.replace(',','') if re.search(r'\d,\d',s) else s; s=re.sub(r"[^a-z0-9' ]",' ',s.lower().replace('’',"'").replace('-',' ').replace('pc dogs','p c dogs').replace('p.c.','p c')); s=re.sub(r'\b([a-z])(\d+)\b',r'\1 \2',s); s=re.sub(r'\b(\d+)(mm|d)\b',r'\1 \2',s)
    s=re.sub(r'\d+',lambda m:num(int(m[0])) if int(m[0])<1000 else m[0],s)
    for a,b in (('millimetre','millimeter'),('colour','color'),('proto cad','protocad'),(' mm ',' millimeters '),("where's",'where is')): s=(' '+s+' ').replace(a,b)
    return s.split()
def compare(a,b): A,B=clean(a),clean(b); m=difflib.SequenceMatcher(None,A,B); return round(m.ratio(),3),[(' '.join(A[i:j]),' '.join(B[k:n])) for o,i,j,k,n in m.get_opcodes() if o!='equal']
def hear(f):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-af','adelay=350,apad=pad_dur=0.35','-ac','1','-ar','16000','work/h.wav'],check=True)
    return json.loads(subprocess.run(['curl','-s','-m','60','--form-string','response_format=json','--form-string','language=en','-F','file=@work/h.wav','http://127.0.0.1:8000/v1/audio/transcriptions'],capture_output=True).stdout)['text'].strip()
def load(p): return json.load(open(p)) if os.path.exists(p) else {}
if __name__=='__main__':
    H=load('work/heard.json'); best=load('work/takes.json')
    for i in sys.argv[1:] or L:
        R=[]
        for f in sorted(glob.glob(f'takes/{i}-*.wav')):
            k=os.path.basename(f)[:-4]; H[k]=hear(f)
            with wave.open(f) as w: n=w.getnframes()/w.getframerate()
            g,d=compare(L[i],H[k]); R.append((g,k,round(n,2),d))
        R.sort(key=lambda r:(-r[0],r[2])); best[i]=R[0][1]; print(i,*R[0],'| others',[(r[0],r[3]) for r in R[1:]] if R[0][0]<1 else '',flush=True)
    json.dump(H,open('work/heard.json','w'),indent=0); json.dump(best,open('work/takes.json','w'),indent=0)
