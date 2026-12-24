import sys,collections
sys.path.insert(0,sys.argv[1]); import flat
c=collections.Counter(); types=collections.Counter(); bad=[]
for fn in sys.argv[2:]:
    b=open(fn,'rb').read()
    if b[0]!=0x34: continue
    try:
        for r in flat.walk(b,flat.find(b)):
            last=r; 
            if r[1][0]: types[r[1][0]&127]+=1
            if r[1][0] and not (r[1][0]&127) in (1,2,3,4,5,6,7,8,11,13): raise ValueError(r[1][0])
        c['ok' if last[1][0]==0 else 'end?']+=1
    except Exception as e: c['bad']+=1; bad.append((fn[-24:],str(e)[:60]))
print(c,types); print(bad[:12])
