"""hear.py [ID...] - on the laptop: has the recogniser on this machine write down every take, and ranks them against the script. Writes work/heard.json and work/takes.json (the best take of each line)"""
import difflib,glob,json,os,re,subprocess,sys,wave
L={q.split('|')[1]:q.split('|')[2] for q in open('plan/script.txt') if q[0]!='#'}
U='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); TT='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def two(n): return U[n] if n<20 else TT[n//10]+(' '+U[n%10] if n%10 else '')
def num(n):
    if n<100: return two(n)
    if n%1000==0: return two(n//1000)+' thousand'
    if n%100==0: return two(n//100)+' hundred'
    if 2000<n<2010: return 'two thousand and '+two(n%100)
    return two(n//100)+' '+two(n%100)      # as the script says sizes: thirty-six fifty-two
def clean(s):
    s=s.lower().replace('’',"'"); s=re.sub(r'(\d),(\d)',r'\1\2',s); s=s.replace("'s",' is').replace("'",'')
    s=re.sub(r'\b3d\b','three d',s).replace('dxf','d x f'); s=re.sub(r"[^a-z0-9 ]",' ',s); s=re.sub(r'\d+',lambda m:' '+num(int(m[0]))+' ',s)
    s=' '+' '.join(s.split())+' '
    for a,b in ((' hundred and ',' hundred '),(' metre',' meter'),('millimetre','millimeter'),(' grey ',' gray '),(' colour',' color'),(' floor plan ',' floorplan ')): s=s.replace(a,b)
    return s.split()
def compare(a,b): A,B=clean(a),clean(b); m=difflib.SequenceMatcher(None,A,B); return round(m.ratio(),3),[(' '.join(A[i:j]),' '.join(B[k:n])) for o,i,j,k,n in m.get_opcodes() if o!='equal']
def join(k):
    o=b''; r=22050
    for f in sorted(glob.glob(f'takes/{k}.*.wav')):
        with wave.open(f) as w: o+=(b'\0\0'*int(.3*r) if o else b'')+w.readframes(w.getnframes())
    with wave.open('work/j.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(r); w.writeframes(o)
    return len(o)/2/r
def hear(f):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-af','adelay=350,apad=pad_dur=0.35','-ac','1','-ar','16000','work/h.wav'],check=True)
    return json.loads(subprocess.run(['curl','-s','-m','60','--form-string','response_format=json','--form-string','language=en','-F','file=@work/h.wav','http://127.0.0.1:8000/v1/audio/transcriptions'],capture_output=True).stdout)['text'].strip()
def load(p): return json.load(open(p)) if os.path.exists(p) else {}
if __name__=='__main__':
    H=load('work/heard.json'); best=load('work/takes.json')
    for i in sys.argv[1:] or L:
        R=[]
        for k in sorted({os.path.basename(f).split('.')[0] for f in glob.glob(f'takes/{i}-*.wav')}):
            n=join(k); H[k]=H.get(k) or hear('work/j.wav'); g,d=compare(L[i],H[k]); R.append((g,k,round(n,2),d))
        R.sort(key=lambda r:(-r[0],r[2])); best[i]=R[0][1]; print(i,*R[0],'| others',[(r[0],r[3]) for r in R[1:]] if R[0][0]<1 else sum(r[0]==1 for r in R),flush=True)
    json.dump(H,open('work/heard.json','w'),indent=0); json.dump(best,open('work/takes.json','w'),indent=0)
