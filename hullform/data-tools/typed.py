"""typed.py: the hulls that are typed in by numbers. Each is base() with one thing changed."""
from lib import base,ch
def mid(col,v,line=2): return lambda: ch(base(),3,line,col,v)
def allsec(f):
    def g():
        h=base()
        for i,(x,rows) in enumerate(h): h[i]=f(i,x,rows)
        return h
    return g
def scaled(k): return allsec(lambda i,x,rows:[x if i==0 else x*k,[(r[0]*k,r[1]*k,r[2],r[3]) for r in rows]])
def raised(d): return allsec(lambda i,x,rows:[x,[(r[0],r[1]+d,r[2],r[3]) for r in rows]])
def dec4():
    st=[(0,.3456,0,0),(0,-.1234,0,1),(0,-.2345,0,1)]; m=[(.5678,.3456,0,0),(.4321,-.1234,.0123,.9876),(0,-.2345,0,.5432)]
    return [[-.0012,st]]+[[x,list(m)] for x in (0,1.2345,3.9999)]
def stem_full():
    h=base(); h[0][1]=[(.6,.3,0,0),(.3,-.1,0,.5),(0,-.2,.1,.4)]; return h
def posx(i,v):
    def g():
        h=base(); h[i][0]=v; return h
    return g
T={
 'BASE':base,
 'VC05':mid(3,.5), 'VC00':mid(3,0), 'VC01':mid(3,.1), 'VC2':mid(3,2), 'VCNEG':mid(3,-.2),
 'SC02':mid(2,.2), 'SCNEG':mid(2,-.2),
 'TOPCTL':lambda: ch(ch(base(),3,1,2,.3),3,1,3,.7),
 'OUTPT':mid(0,.45), 'UPPT':mid(1,-.15), 'SECTPOS':posx(2,2.5),
 'KEELOUT':mid(0,.1,3), 'KEELNEG':mid(0,-.1,3), 'TUMBLE':mid(0,.3,1),
 'STEMFWD':lambda: ch(base(),1,1,0,.5), 'STEMFULL':stem_full,
 'NEGPOS':allsec(lambda i,x,rows:[x-4,rows]), 'DEC4':dec4,
 'BIG':scaled(100), 'TINY':scaled(.01),
 'ALLDRY':raised(.5), 'ALLWET':raised(-.5),
}
def fair():
    f=lambda g,h,b,z,k:[(g,h,0,0),(b,z,0,.5),(0,k,0,.1)]
    return [[0,[(.3,.55,0,0),(.15,.15,0,.5),(0,-.05,0,.5)]],[1,f(.5,.45,.4,.05,-.1)],[2,f(.6,.4,.5,0,-.15)],[3,f(.45,.45,.35,.1,0)]]
T['FAIR']=fair
def chine():
    f=lambda a,b,c,d:[(a,.4,0,0),(b,.1,0,1),(c,-.1,0,1),(0,d,0,1)]
    return [[0,[(.25,.5,0,0),(.15,.2,0,1),(.05,0,0,1),(0,-.1,0,1)]],[1,f(.6,.55,.4,-.2)],[2.5,f(.75,.7,.5,-.25)],[4,f(.6,.55,.4,-.15)]]
def tunnel():
    f=lambda:[(.9,.4,0,0),(.85,-.25,0,1),(.4,-.25,0,1),(0,-.02,0,1)]
    return [[-.001,[(0,.4,0,0),(0,-.25,0,1),(0,-.25,0,1),(0,-.02,0,1)]],[0,f()],[1.5,f()],[3,f()]]
def wineglas():
    f=lambda k:[(.9*k,.6,0,0),(.85*k,.1,0,.5),(.35*k,-.3,.5,.3),(0,-1*k,-.3,.8)]
    return [[0,[(.5,.8,0,0),(.35,.4,0,.5),(.2,-.1,0,.5),(0,-.3,0,.5)]],[1.5,f(.8)],[3,f(1)],[4.5,f(.75)]]
T.update(CHINE=chine,TUNNEL=tunnel,WINEGLAS=wineglas)
