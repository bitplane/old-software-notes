"""build.py - makes private probe drawings, to see what the program makes of each number: python3 -I build.py OUTDIR"""
import struct,sys
P=struct.pack
def blk(t,d,short=0): d+=b'\0'*(len(d)&1); return t.encode()+P('>I',len(d)-short)+d
def f(*x): return P(f'>{len(x)}f',*x)
def ob(t,lay,pen,*x): return blk(t,P('>II',lay,pen)+f(*x))
def text(lay,pen,x,y,s,font=1,h=5000,w=1.0,a=0,sl=0,fl=1,st=None):
    e=lambda b: b+b'\0'*(2-len(b)%2) if len(b)%2==0 else b+b'\0'
    t=s.encode('latin1'); st=bytes([1])*len(t) if st is None else st
    return blk('TEXT',P('>II',lay,pen)+f(x,y)+P('>I',font)+f(h)+P('>d',w)+f(a,sl)+P('>I',fl)+e(t)+e(st))
def poly(lay,pen,x,y,pts): d=f(*pts); return blk('POLY',P('>II',lay,pen)+f(x,y)+P('>I',len(d))+d,4)
def grp(kind,members,extra=b'',head=None): return blk('GRP ',(head or P('>II',0,0)+P('>II',kind,len(members))+b'\0'*10)+extra+b''.join(members))
def pen(n,w,p,c): return blk('PEN ',P('>IHHH',n,w,p,c))
def lay(n,fl,c,s): return blk('LAYR',P('>IHH',n,fl,c)+s.encode('latin1')+b'\0')
def drawing(objs,pens,lays,fonts=(),orig=(0,0),scale=1.0,grid=None):
    v=blk('ORIG',f(*orig))+blk('RULR',P('>d',scale))+blk('GRID',grid or bytes.fromhex('0008')+f(1000,1000,1000,1000))+blk('AXIS',b'\0\0'+f(0,1.5707963))
    b=blk('VARS',v)+blk('PENS',b''.join(pens))+blk('LIBS',b'')+blk('FONS',b''.join(blk('FONT',P('>I',i+1)+n.encode()+b'\0') for i,n in enumerate(fonts)))+blk('LYRS',b''.join(lays))+blk('GO2D',b''.join(objs))
    return b'MXCDDRAW'+P('>II',1,len(b))+b
if __name__=='__main__':
    o=sys.argv[1]+'/'; r=3.14159265/180
    pens=[pen(1,0,0,1)]+[pen(2+i,i,0,1) for i in range(6)]+[pen(8+i,0,i,1) for i in range(6)]+[pen(14+i,1,0,i) for i in range(8)]
    L=[ob('LINE',1,2+i,10000,100000-6000*i,50000,100000-6000*i) for i in range(6)]+[ob('LINE',1,8+i,60000,100000-6000*i,100000,100000-6000*i) for i in range(6)]+[ob('LINE',1,14+i,110000,100000-6000*i,150000,100000-6000*i) for i in range(8)]
    open(o+'p-pens','wb').write(drawing(L,pens,[lay(1,0x53,1,'eins')]))
    ax=[ob('LINE',1,8,x-45000,y,x+45000,y) for x,y in((50000,50000),(150000,50000))]
    open(o+'p-reac','wb').write(drawing(ax+[ob('REAC',1,2,50000,50000,40000,20000,30*r,10*r,100*r),ob('EARC',1,2,150000,50000,40000,20000,10*r,100*r),ob('RELL',1,8,50000,50000,40000,20000,30*r),ob('ELLP',1,8,150000,50000,40000,20000)],pens,[lay(1,0x53,1,'eins')]))
    open(o+'p-poly','wb').write(drawing([ob('LINE',1,8,0,0,100000,0),poly(1,2,20000,10000,[10000,0,0,10000,10000,10000,20000,0,0,-10000])],pens,[lay(1,0x53,1,'eins')]))
    open(o+'p-layer','wb').write(drawing([ob('LINE',i+1,2,0,10000*i,50000,10000*i) for i in range(8)],pens,[lay(i+1,a,4,'%02x'%a) for i,a in enumerate((0x53,0x51,0x11,0x41,0x55,0x01,0x50,0x05))]))
    open(o+'p-arc','wb').write(drawing(ax+[ob('REAC',1,2,50000,50000,40000,20000,30*r,10*r,100*r),ob('EARC',1,2,150000,50000,40000,20000,10*r,100*r),ob('CARC',1,3,50000,120000,30000,10*r,100*r),ob('LINE',1,8,20000,120000,80000,120000)],pens,[lay(1,0x53,1,'eins')]))
    S=[(1<<i) for i in range(8)]
    T=[text(1,2,10000,100000,'Gerade'),text(1,2,10000,85000,'Breit',w=2.0),text(1,2,10000,70000,'Kursiv',sl=.262),text(1,2,70000,70000,'Gedreht',a=30*r)]
    B=[ob('LINE',1,8,10000,100000,150000,100000)]; X=[lay(1,0x53,1,'eins')]; F=['stdprop.mcfont']
    open(o+'p-text1','wb').write(drawing(B+T,pens,X,F))
    open(o+'p-text2','wb').write(drawing(B+[text(1,2,10000+60000*(i%3),90000-12000*(i//3),'Fl%d'%(1<<i),fl=1<<i) for i in range(8)],pens,X,F))
    open(o+'p-text3','wb').write(drawing(B+[text(1,2,10000+60000*(i%3),90000-12000*(i//3),'St%dx'%(1<<i),st=bytes([1<<i])*(3+len(str(1<<i)))) for i in range(8)],pens,X,F))
    open(o+'p-text4','wb').write(drawing(B+[text(1,2,10000,90000,'33,3<+2>00!x'),text(1,2,10000,75000,'R>Z!5<a!b'),text(1,2,10000,60000,'zwei',font=2),text(1,2,10000,45000,'drei',font=3),text(1,2,60000,45000,'null',font=0)],pens,X,F))
    V=ob('LINE',1,8,60000,30000,60000,110000)
    open(o+'p-align','wb').write(drawing([V]+[text(1,2,60000,100000-14000*i,'Al%d'%a,font=a,h=8000) for i,a in enumerate((1,2,4,0,8))],pens,X,F))
    open(o+'p-fonts','wb').write(drawing([V]+[text(1,2,60000,100000-14000*i,'Fontwill%d'%a,fl=a,h=8000) for i,a in enumerate((1,2,3,0))],pens,X,['stdprop.mcfont','standard.mcfont']))
    open(o+'p-style','wb').write(drawing([V]+[text(1,2,10000+60000*(i%2),90000-14000*(i//2),'Hallo%d'%a,st=bytes([a])*7,h=8000) for i,a in enumerate((1,3,2,4,8,16,32,64,128,5))],pens,X,F))
    open(o+'p-grp','wb').write(drawing([grp(k,[ob('LINE',1,2,20000*k,0,20000*k+15000,0),ob('LINE',1,2,20000*k,0,20000*k,15000)]) for k in range(6)],pens,X,F))
