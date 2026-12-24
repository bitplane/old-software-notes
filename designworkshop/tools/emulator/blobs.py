import sys
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGB'); p=im.load(); W,H=im.size
# solid 5x5-ish black squares = corner handles
out=[]
def blk(x,y): r,g,b=p[x,y]; return r<60 and g<60 and b<60
for y in range(62,735):
    for x in range(72,785):
        if all(blk(x+i,y+j) for i in range(4) for j in range(4)): out.append((x+1.5,y+1.5))
g=[]
for x,y in out:
    for q in g:
        if abs(q[0][0]-x)<5 and abs(q[0][1]-y)<5: q.append((x,y)); break
    else: g.append([(x,y)])
print(*[f"{sum(a for a,_ in q)/len(q):.1f},{sum(b for _,b in q)/len(q):.1f}" for q in g])
