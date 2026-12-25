"""pick.py [ID...] - the recogniser hears six takes of every line; the one closest to the script goes to voice/, ties to the one of middle length"""
import glob,json,re,wave,subprocess,difflib,shutil,sys,os
U={'60':'sixty','120':'a hundred and twenty','240':'two hundred and forty','1.2':'one point two','38':'thirty eight','40':'forty','33':'thirty three','26':'twenty six','1997':'nineteen ninety seven','turbocad':'turbo cad','around':'around','18':'eighteen','12':'twelve','24':'twenty four','14':'fourteen','96':'ninety six','114':'a hundred and fourteen','31':'thirty one','72':'seventy two','5':'five','8':'eight','disc':'disk','1998':'nineteen ninety eight','fastcad32':'fastcad 32','15':'fifteen','13':'thirteen','30':'thirty','16':'sixteen','10':'ten','135':'a hundred and thirty five','4':'four','2':'two','1':'one','6':'six','3':'three','7':'seven','eff7':'f seven','polly':'poly','bézier':'bezier','3.1':'three point one','1993':'nineteen ninety three','93':'ninety three','2:1':'two to one','grey':'gray','millimetre':'millimeter','millimetres':'millimeters','mm':'millimeters','colour':'color','colours':'colors','centre':'center','mpi':'m p i','f7':'f seven','okay':'ok','cad/draw':'cad draw','caddraw':'cad draw','half-millimeter':'half millimeter','bézier':'bezier','1/2':'half','sawn':'sawed'}
def clean(s): s=s.replace('%',' percent').replace('wine sap','Winesap').replace('Wine sap','Winesap'); w=[x.strip('.') for x in re.sub(r"[^a-zé0-9.'/: ]",' ',s.lower().replace('’',"'").replace('-',' ')).split()]; return ' '.join(U.get(x.strip(':/'),x.strip(':/')) for x in w).replace('polyline','poly line').split()
F='voice/list.json'; L=json.load(open(F)) if os.path.exists(F) else {}
for q in open('plan/script.txt'):
    if q[0]=='#': continue
    _,l,text,_=q.rstrip('\n').split('|'); S=re.split(r'(?<=[.?]) ',text); R=[]
    if sys.argv[1:] and l not in sys.argv[1:]: continue
    for n in range(int(os.environ.get("B",20))):
        W=sorted(glob.glob(f'alt/{l}-{n}.*.wav')); d=b''; N=[]
        if len(W)!=len(S): print('sentences differ',l,len(W),len(S)); break
        for f in W:
            with wave.open(f) as w: b=w.readframes(w.getnframes()); r=w.getframerate(); N.append(round(w.getnframes()/r,2))
            d+=b+bytes(2*int(.25*r))
        with wave.open('work/a.wav','wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(r); o.writeframes(bytes(int(.3*r)*2)+d)
        t=json.loads(subprocess.run(['curl','-s','-m','60','-F','file=@work/a.wav','--form-string','response_format=json','--form-string','language=en','http://127.0.0.1:8000/v1/audio/transcriptions'],capture_output=True).stdout)['text']
        A,B=clean(text),clean(t); m=difflib.SequenceMatcher(None,A,B); R.append([-round(m.ratio(),3),sum(N),n,N,W,[(' '.join(A[i:j]),' '.join(B[a:b])) for o,i,j,a,b in m.get_opcodes() if o!='equal']])
    if not R: continue
    mid=sorted(x[1] for x in R)[len(R)//2]; R.sort(key=lambda x:(x[0],abs(x[1]-mid))); b=R[0]; print(l,-b[0],'take',b[2],round(b[1],1),b[5],'of',sorted(-x[0] for x in R)[-5:],flush=True)
    for k,f in enumerate(b[4]): shutil.copy(f,f'voice/{l}.{k}.wav')
    L[l]=[[S[k],b[3][k]] for k in range(len(S))]
json.dump(L,open(F,'w'),indent=0); print('all',round(sum(n for l in L.values() for _,n in l),1),'sentences',sum(map(len,L.values())))
