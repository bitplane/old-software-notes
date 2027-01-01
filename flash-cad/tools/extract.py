import re,os
M=os.environ['W']+'/txt/manual.txt'
L=[(int(a),b) for a,b in (l.rstrip('\n').split(':',1) for l in open(M))]
def clean(s): return re.sub(r'  +',' ',s.strip().lstrip('#').strip())
# function sections start at a line "Function name:"
idx=[i for i,(n,t) in enumerate(L) if t.strip().startswith('Function name')]
def title_before(i):
    for j in range(i-1,max(i-6,0),-1):
        if L[j][1].startswith('# '): return j
    return i-1
starts=[title_before(i) for i in idx]
out=['# FLASH! CAD: what the on-line manual says, per command','',
 'Condensed by script from the on-line MANUAL (program key H). Numbers = manual line numbers; "FIND"/page down in the program reaches them.',
 'Full text in the work folder: `txt/manual.txt` (6864 lines, OCR from the screen; `~` is the double-arrow sign). Nothing here is tried: see explored.md.','']
for k,(s,i) in enumerate(zip(starts,idx)):
    e=starts[k+1] if k+1<len(starts) else len(L)
    body=[(n,t) for n,t in L[i+1:e]]
    name=clean(body[0][1]) if body else '?'
    desc=[];subs=[];proc=[];mode='desc'
    for n,t in body[1:]:
        c=clean(t)
        if not c: continue
        if re.match(r'Sub-?menu',c): mode='sub'; continue
        if re.match(r'(Procedure|Method|Steps)',c,re.I) and len(c)<70: mode='proc'; proc.append(c); continue
        if mode=='desc':
            if len(' '.join(desc))<260: desc.append(c)
        elif mode=='sub':
            if re.match(r'\|.{1,12}\|',c): subs.append(c.strip('|'))
            elif re.match(r'\d+\.',c): mode='proc'; proc.append(c)
        else: proc.append(c)
    text=' '.join(proc); text=re.sub(r'(\w)- (\w)',r'\1\2',text)
    if len(text)>900: text=text[:900].rsplit(' ',1)[0]+' [...]'
    out.append(f'## {name} (line {L[s][0]})')
    out.append(' '.join(desc)[:320])
    if subs: out.append('Submenu: '+', '.join(s.replace('|',' ') for s in subs))
    if text: out.append(text)
    out.append('')
# general sections
def rng(a,b): return ' '.join(clean(t) for n,t in L if a<=n<b and clean(t))
for h,a,b,m in [('Windows and picks (CC PC CUT SNG MLT)',1065,1149,1500),('Vectors and groups',575,665,1500),('Tables, resolution',665,813,1200),('Levels',917,1021,900)]:
    out+= ['## '+h+f' (line {a})', rng(a,b)[:m], '']
open(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','from-manual.md'),'w').write('\n'.join(out))
print(len(idx), len('\n'.join(out)))
