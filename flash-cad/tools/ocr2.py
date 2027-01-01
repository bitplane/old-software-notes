import pickle,collections,os
W=os.environ['W']+'/man/'
allp,cnt=pickle.load(open(W+'cells.pkl','rb')); gl=pickle.load(open(W+'glyphs.pkl','rb'))
m='etoniarshcldup.fmgwb'+'yvTSACE|IR"k-OND,PL:'+'1x0FM()GH3U2WzYX46*9'+'58/Vq!~BZKQ\'j7&=+<>]'+'@[J?;#$%^_{}\\'
assert len(m)==93,len(m)
mp={g:m[i] for i,g in enumerate(gl[:93])}
# page order: h1 h2 h3 p003..; line numbers 1,17,33,49...
out=[]
for i,(f,c) in enumerate(allp):
    start=1+16*i
    for j,l in enumerate(c):
        t=''.join(mp.get(g,'?') if any(g) else ' ' for g,_ in l).rstrip()
        cols=collections.Counter(col for g,col in l if col and any(g))
        y=cols and cols.most_common(1)[0][0]
        mark='# ' if y and y[0]>180 and y[1]>150 and y[2]<100 else ''
        out.append((start+j, mark+t.strip() if mark else t))
seen={}
for n,t in out: seen[n]=t
open(os.environ['W']+'/txt/manual.txt','w').write('\n'.join(f'{n}:{seen[n]}' for n in sorted(seen) if seen[n].strip())+'\n')
heads=[f'{n}:{seen[n][2:]}' for n in sorted(seen) if seen[n].startswith('# ')]
open(os.environ['W']+'/txt/manual-heads.txt','w').write('\n'.join(heads)+'\n')
print(len(seen),len(heads))
