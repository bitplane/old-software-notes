"""choose.py - ranks the takes by what the recogniser wrote down; prints the best of each line"""
import json,re,difflib,sys
H=json.load(open('work/heard.json')); L={q.split('|')[1]:q.split('|')[2] for q in open('plan/script.txt') if q[0]!='#'}
N={'2000':'two thousand','30':'thirty','54':'fifty four','99':'ninety nine','7x8':'seven by eight','8':'eight','7':'seven','centre':'center','metres':'meters','metre':'meter','2':'two','3':'three','4':'four'}
U='zero one two three four five six seven eight nine'.split()
def clean(s): return ' '.join(N.get(w,w) for w in re.sub(r"[^a-z0-9äöüß' ]",' ',re.sub(r'(\d)\.(\d+)',lambda m:m[1]+' point '+' '.join(U[int(c)] for c in m[2]),s.lower()).replace('’',"'").replace('-',' ')).split()).split()
O={}
for k,h in H.items():
    i=k.split('.')[0]; A,B=clean(L[i]),clean(h['en']); m=difflib.SequenceMatcher(None,A,B); bad=[(' '.join(A[a:b]),' '.join(B[c:d])) for o,a,b,c,d in m.get_opcodes() if o!='equal']
    O.setdefault(i,[]).append((round(m.ratio(),3),k,bad,h.get('de','')))
if __name__=='__main__':
    for i in L:
        for r in sorted(O.get(i,[]),reverse=True)[:7 if any('de' in H[r[1]] for r in O.get(i,[])) else 2]: print(*r)
