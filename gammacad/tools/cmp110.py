#!/usr/bin/env python3
# cmp110.py OLD.GC1 CONVERTED.GC1 - compare a 1.10 drawing with the same drawing opened and saved by 3.00
import sys,struct,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import gc110,gc1dump,gc1rec
A=[r for r in gc110.recs(open(sys.argv[1],'rb').read()) if r[1] in(1,2,3,6,7,8)]
B=[r for r in gc1rec.recs(gc1dump.load(sys.argv[2])[0]) if r[2] in(1,2,3,6,7,8)]
D=lambda b,a,k:struct.unpack_from('<%dd'%k,b,a); bad=0
def nums3(t,b):
    c=struct.unpack_from('<I',b,2)[0]; x=list(D(b,6,2))
    if t in(1,2,6): x+=[struct.unpack_from('<H',b,22)[0],*D(b,24,(len(b)-24)//8)]
    elif t==7: x+=[struct.unpack_from('<H',b,22)[0]-100,*D(b,24,1)]
    elif t==8: h,w,a,o=D(b,24,4); x+=[struct.unpack_from('<H',b,22)[0],h/2,a,o]
    elif t==3: n=struct.unpack_from('<H',b,22)[0]; r,sx,sy=D(b,24+n,3); x+=[r,sx-1,sy-1]
    return c,x
for a,b in zip(A,B):
    e=a[2]; x=list(e[1])
    if a[1] in(1,2,6): x+=[e[2],e[3],*e[4]]
    elif a[1]==7: x+=e[2:4]
    elif a[1]==8: x+=[e[2],*e[3]]
    elif a[1]==3: x+=[e[3][0],e[3][1],e[3][1]]
    c,y=nums3(b[2],b[3])
    if a[1]!=b[2] or int(e[0].split(':')[1],16)!=c or len(x)!=len(y) or max(abs(p-q) for p,q in zip(x,y))>1e-9:
        bad+=1
        if bad<4: print(a,b[2],hex(c),y)
print(sys.argv[1].split('/')[-1],len(A),len(B),'different',bad)
