#!/usr/bin/python3 -I
"""geo.py - the bench as numbers, in inches, and every check of the plan"""
from math import *
T=tan(radians(30)); CX,CY=46,56
def poly(c,a0,w=5.5,cx=CX,cy=CY):  # side at the bottom: inner edge at distance a0, long edge first
    a1=a0+w; return [(cx-a1*T,cy-a1),(cx+a1*T,cy-a1),(cx+a0*T,cy-a0),(cx-a0*T,cy-a0)]
def rows(first): return [first,first+6,first+12]
def frac(v,d=16): n=round(v*d); w,r=divmod(n,d); g=gcd(r,d); return f'{w} {r//g}/{d//g}' if r else str(w)
if __name__=='__main__':
    W=5.5; around=72; dia=around/pi; print('tape 72 around ->',round(dia,2),'across, call it 23; radius 11.5')
    for name,f in (('guess, trunk 19',15.5),('real, trunk 23',17.5)):
        print(name,'gap',f-(9.5 if f<16 else 11.5)); L=[2*T*(a+W) for a in rows(f)]; S=[2*T*a for a in rows(f)]
        print(' long',[round(v,3) for v in L],[frac(v) for v in L],'short',[round(v,3) for v in S],[frac(v) for v in S],'sum long',round(sum(L),2))
    print('one inch out adds',round(2*T,4),' two inches',round(4*T,3))
    L=[2*T*(a+W) for a in rows(17.5)]; S=[2*T*a for a in rows(17.5)]; kerf=1/8/cos(pi/6)
    strip=sum((l+s)/2 for l,s in zip(L,S))+W*T+4*kerf; print('one side from one 2x6, middle board turned:',round(strip,2),'of 96, over',round(96-strip,2),'; not turned',round(sum(L)+4*kerf,2))
    depth=3*W+2*.5; out=17.5+depth; print('seat depth',depth,'flat to flat',2*out,'corner to corner',round(2*out/cos(pi/6),2),'area sq ft',round(6*sum((l+s)/2*W for l,s in zip(L,S))/144,1))
    b=19; post=18-1.5-3.5; per=b+2*post; print('leg set: bearer',b,'+ 2 posts',post,'=',per,'; two sets + 5 cuts',2*per+5*kerf,'of 96 -> 4x4s:',6/2)
    print('cleats: 6 x 15.5 + 6 cuts =',6*15.5+6*kerf,'of 96 -> 2x4s: 1'); r0=17.5/cos(pi/6); r1=out/cos(pi/6); print('corner line from',round(r0,2),'to',round(r1,2),'long',round(r1-r0,2),'; bearer from 20.25 to',20.25+b,'clear of the bark by',20.25-11.5,'; seat at its outer end reaches',round((r1-20.25-b)*3**.5,2),'each side of the joint, needs 1.75'); assert (r1-20.25-b)*3**.5>1.75
