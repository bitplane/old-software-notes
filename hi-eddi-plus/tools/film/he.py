from vice import *
COL=[1,15,7,13,3,14,4,10,8,5,12,6,2,9,11,0]
F=dict(draw=(40,8),thick=(40,24),line=(40,40),rec=(40,56),circle=(40,72),paint=(40,88),spray=(40,104),move=(104,34),recall=(104,56),x=(88,72),o=(104,72),u=(120,72),mirror=(104,88),turn=(104,104),append=(162,24),stamp=(162,40),get=(162,56),erase=(162,72),zoom=(156,98),text=(216,34),walk=(17,128),seq=(17,160),dir=(38,184),load=(96,184),save=(160,184),disk=(224,184))
for i,n in enumerate('23456'):
    X=248+16*i; F[n]=(X,40); F['copy'+n]=(X,56); F['exor'+n]=(X,72); F['or'+n]=(X,88); F['and'+n]=(X,104)
for i,c in enumerate(COL):
    for r,n in enumerate(('bf','bb','tf','tb')): F[n+str(c)]=(40+16*i,121+16*r)
class He(Vice):
    fast=False
    def m(s,x,y,t=None):
        if s.fast: s.pos=(x,y); s.tick(3)
        else: s.move(x,y,t)
    def tab(s): s.key('space',gap=12)
    def pick(s,n,t=None,dwell=12,after=14):
        s.tab(); s.m(*F[n],t); s.tick(2 if s.fast else dwell); s.press(gap=after); s.idle()
    def pt(s,x,y,t=None): s.m(x,y,t); s.tick(2 if s.fast else 8); s.press(); s.idle()
    def ln(s,x0,y0,x1,y1,t=None): s.pt(x0,y0,t); s.pt(x1,y1,t)
def boot(snap):
    v=He(); v.start(); v.undump(snap); v.start(); v.tick(2); return v
def sweep(v,x0,y0,x1,y1,sp=130):   # hold fire and run over rows of 8x8 cells
    y=y0; d=1; v.m(x0,y0); v.fire=1; v.tick(4)
    while 1:
        a,b=(x0,x1) if d>0 else (x1,x0); n=max(1,int(abs(b-a)/sp*60))
        for i in range(1,n+1): v.pos=(a+(b-a)*i/n,y); v.tick()
        v.tick(3)
        if y>=y1: break
        for i in range(1,5): v.pos=(b,y+2*i); v.tick()
        y+=8; d=-d; v.tick(2)
    v.fire=0; v.tick(10); v.idle()
