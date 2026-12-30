# chg.py SEG : lengths (in pictures) between changes of a recording, as runs
import sys,struct
d=open(f'{sys.argv[1]}','rb').read(); i=0; k=0; ch=[]
while i<len(d):
    l=struct.unpack('<I',d[i:i+4])[0]; i+=4
    if l: ch.append(k); i+=l
    k+=1
g=[y-x for x,y in zip(ch,ch[1:])]; out=[]; s=0
for n,v in enumerate(g):
    if out and out[-1][1]==v: out[-1][2]+=1
    else: out.append([ch[n],v,1])
print(k,[(a,v,c) for a,v,c in out if c>2])
