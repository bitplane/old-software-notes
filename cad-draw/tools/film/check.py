import math
from geo import *
from PIL import Image,ImageDraw
S=8
def pic(open_):
    im=Image.new('RGB',(130*S,125*S),'white'); 
    def T(s): return [((x+80)*S,(73-y)*S) for x,y in s]
    def poly(s,col,holes=(),line='black'):
        m=Image.new('1',im.size,0); d=ImageDraw.Draw(m); d.polygon(T(flat(s)),fill=1)
        for h in holes: d.polygon(T(flat(h)),fill=0)
        im.paste(Image.new('RGB',im.size,col),(0,0),m); d=ImageDraw.Draw(im)
        if line:
            for q in (s,*holes): f=T(flat(q)); d.line(f+[f[0]],fill=line,width=3)
    h=6 if open_ else 0; B=(230,190,75); W=(153,204,255)
    U=lambda s:[('c',)+tuple((x,y+h) for x,y in p[1:]) if p[0]=='c' else (p[0],p[1]+h) for p in s]
    poly(WIN,W,line=None); 
    if open_: poly(WOPEN,W,line=None)
    poly(U(CUP),B,[U(CUPH)]); poly(U(WASH),(60,60,60),[U(WASHH)]); poly(U(SCREW),B); poly(U(SPIN),B)
    for a,b in THREAD: ImageDraw.Draw(im).line(T([(a[0],a[1]+h),(b[0],b[1]+h)]),fill='black',width=2)
    poly(U(HANDLE),B); poly(BODY,B,[CAV])
    for s,c in ((BON,B),(PACK,(200,70,50)),(NUT,B)): poly(s,c); poly(mir(s),c)
    return im
a,b=pic(0),pic(1); o=Image.new('RGB',(a.width*2,a.height)); o.paste(a,(0,0)); o.paste(b,(a.width,0)); o.resize((o.width*3//4,o.height*3//4)).save('work/geo.png')
# wall of the spout: least distance from the channel to the outside
def dist(p,poly):
    m=9e9
    for (x1,y1),(x2,y2) in zip(poly,poly[1:]+poly[:1]):
        dx,dy=x2-x1,y2-y1; L=dx*dx+dy*dy or 1; t=max(0,min(1,((p[0]-x1)*dx+(p[1]-y1)*dy)/L)); m=min(m,math.hypot(p[0]-x1-t*dx,p[1]-y1-t*dy))
    return m
bd=flat(BODY); up_=flat([(-12,11),CAV[9]]); lo=flat([(-57,-12),CAV[11]])
for n,c in (('top wall',up_),('under wall',lo)):
    d=[(round(dist(p,bd),2),tuple(round(v) for v in p)) for p in c if p[0]<-17 and p[1]>-9]; print(n,min(d),max(d))
print('channel width',min(dist(p,up_[1:]) if 0 else min(math.hypot(p[0]-q[0],p[1]-q[1]) for q in up_) for p in lo if p[0]<-14), max(min(math.hypot(p[0]-q[0],p[1]-q[1]) for q in up_) for p in lo if p[0]<-14))
mid=[dist(p,bd) for p in flat([(-14,13),WOPEN[5]]) if p[0]<-17]; print('water edge inside top wall',round(min(mid),2))
