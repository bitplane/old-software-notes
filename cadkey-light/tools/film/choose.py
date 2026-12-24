"""choose.py - ranks the takes by what the recogniser wrote down; prints each line's best and writes work/takes.json"""
import json,re,difflib,wave
H=json.load(open('work/heard.json')); L={q.split('|')[1]:q.split('|')[2] for q in open('plan/script.txt') if q[0]!='#'}
U='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); Z='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def num(m):
    n=int(m[0]); 
    if n==1995: return 'nineteen ninety five'
    if n<20: return U[n]
    if n<100: return Z[n//10]+(' '+U[n%10] if n%10 else '')
    return ' '.join(U[int(c)] for c in m[0])
def clean(s): s=re.sub(r"[^a-z0-9' ]",' ',s.lower().replace('’',"'").replace('-',' ').replace('dxf','d x f').replace('dwg','d w g').replace('mm',' millimeters')); return re.sub(r'\d+',num,s).replace('cadkey','cad key').replace('axiometric','axonometric').split()
if __name__=='__main__':
    B={}
    for k,h in H.items():
        i=k.split('.')[0]
        if i not in L: continue
        a,b=clean(L[i]),clean(h['en']); m=difflib.SequenceMatcher(None,a,b); w=wave.open(f'takes/{k}.wav'); d=w.getnframes()/w.getframerate()
        B.setdefault(i,[]).append((round(m.ratio(),3),k,round(d,1),[(' '.join(a[p:q]),' '.join(b[r:s])) for o,p,q,r,s in m.get_opcodes() if o!='equal']))
    C={}
    for i in L:
        top=sorted(B[i],key=lambda x:(-x[0],x[2]))
        med=sorted(x[2] for x in B[i])[len(B[i])//2]; best=min((x for x in B[i] if x[0]==top[0][0]),key=lambda x:abs(x[2]-med)); C[i]=best[1]
        print(*best)
    json.dump(C,open('work/takes.json','w'))
