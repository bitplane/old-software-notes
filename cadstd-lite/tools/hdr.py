# hdr.py A B.. : where the headers of drawings differ from the first one
import sys,struct
F=[open(f,'rb').read() for f in sys.argv[1:]]; H=[b[:b.find(b'\x09EndOfHead')+10] for b in F]
for f,h in zip(sys.argv[1:],H): 
    d=[i for i in range(min(len(h),len(H[0]))) if h[i]!=H[0][i]]; runs=[]
    for i in d:
        if runs and i-runs[-1][1]<4: runs[-1][1]=i
        else: runs.append([i,i])
    print(f,len(h)); 
    for a,b in runs: print(f'   {a:4x}-{b:4x}  {H[0][a:b+1].hex(" ")}  ->  {h[a:b+1].hex(" ")}')
