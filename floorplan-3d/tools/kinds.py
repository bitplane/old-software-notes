# kinds.py FILE... - after every end mark (a u32 that holds its own place in the file) tell what object begins
import sys, os, struct; sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0])))
import fp
for f in sys.argv[1:]:
    d,i,b,u=fp.body(f); print(os.path.basename(f), len(b))
    s=[p for p in range(len(b)-4) if struct.unpack_from('<I',b,p)[0]==p+i]
    o=[]
    for k,p in enumerate(s):
        n,a,c=struct.unpack_from('<IHH',b,p+4) if p+12<=len(b) else (0,0,0); e=s[k+1]-p-4 if k+1<len(s) else len(b)-p-4
        o.append(f'{p+4:x}:#{n}({a},{c}) {e}')
    print('  ','  '.join(o)[:1500])
