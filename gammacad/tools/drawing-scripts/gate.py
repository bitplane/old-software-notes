# practice piece: a garden gate, drawn with the mouse at about hand speed. Prints steps for ./e
W='w:0.7'
def P(x,y,b=''): return ['m:%d,%d'%(98.5+58.33*x,735-58.33*y),W,'%s%d,%d'%(b,round(98.5+58.33*x),round(735-58.33*y)),'w:0.3']
def L(*pts): return [s for p in pts for s in P(*p)]+['k:Escape','w:0.4']
def rect(a,b,c,d): return ['a:dr',W]+P(a,b)+P(c,d)+['k:Escape','w:0.4']
def fill(x,y): return ['126,37',W,'150,227',W]+P(x,y)+['k:Escape','w:0.4']
s=['373,63','19,154',W]
s+=rect(1,2,1.5,7)+rect(6.5,2,7,7)                   # posts
s+=rect(1.75,2.5,6.25,3)+rect(1.75,5,6.25,5.5)       # rails
for i in range(9): s+=rect(1.75+i*.5,2.25,2+i*.5,6)  # bars
s+=['shot:p1']
s+=['a:olfc','w:0.8','shot:p2','k:Escape','k:Escape']
s+=['a:olft','w:0.8','shot:p3','k:Escape','k:Escape']
s+=fill(1,4)+fill(7,4)
s+=['294,63',W]+P(4,5)+P(6.25,6.5)+P(1.75,6.5)+['k:Escape']  # arc: centre, start, end
s+=['262,63',W]+L((.5,2),(7.5,2))+['shot:p4']
s+=['a:ddh',W]+P(1.5,2)+P(6.5,2)+P(4,1.5)+['w:1','k:Return','w:0.5','k:Escape']
s+=['a:ddv',W]+P(7,2)+P(7,7)+P(7.5,4.5)+['w:1','k:Return','w:0.5','k:Escape']
s+=['342,63','w:1','t:GARDEN GATE','w:0.8','k:Return',W]+P(3,8.5)+['k:Escape','shot:p5']
print(' '.join("'%s'"%q for q in s))
