import sys,collections
t=[l.strip() for l in open(sys.argv[1],encoding='cp437')]
pairs=list(zip(t[0::2],t[1::2]))
ents=[];cur=None;sec=None
for c,v in pairs:
    if c=='2' and cur and cur[0]=='SECTION': sec=v
    if c=='0':
        if cur: ents.append((sec,cur))
        cur=[v,{}]
    elif cur: cur[1].setdefault(c,v)
for s,(k,d) in ents:
    if s=='ENTITIES' and k=='INSERT': print(d.get('2'),round(float(d.get('10',0))),round(float(d.get('20',0))),d.get('41','1')[:5],d.get('42','1')[:5],d.get('50','0')[:5])
cnt=collections.Counter(k for s,(k,d) in ents if s=='ENTITIES'); print(dict(cnt), file=sys.stderr)
