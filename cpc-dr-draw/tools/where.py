import sys
# where.py A.gray B.gray dir : the pointer position in A, from the difference to B (B = one key press to the dir side)
a=open(sys.argv[1],'rb').read(); b=open(sys.argv[2],'rb').read(); W=768; H=540
cols=[0]*W; rows=[0]*H
for i,(p,q) in enumerate(zip(a,b)):
    if (p>60)!=(q>60): rows[i//W]+=1; cols[i%W]+=1
c=[x for x in range(W) if cols[x]>=14]; r=[y for y in range(H) if rows[y]>=14]
if not c or not r: print('0 0'); sys.exit()
x = c[0] if sys.argv[3]=='Right' else c[-1]
print(x+(1 if x+1 in c else 0), r[0])
