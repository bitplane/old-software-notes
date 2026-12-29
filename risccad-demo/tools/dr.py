#!/usr/bin/env python3
"""dr.py - a.py plus: P:x,y click at paper mm (100% view); X:x,y type Absolute XY then click; A:x,y / N:x,y Adjust/Menu at mm
S:name picture of the drawing area, cropped"""
import sys,a
def px(x,y): return (1+5*x, 41+5*(297-y))
def do(c):
    k,_,v=c.partition(':')
    if k in ('P','A','N'):
        p=px(*map(float,v.split(','))); a.do({'P':'c','A':'a','N':'n'}[k]+':%d,%d'%p); a.do('w:.4')
    elif c=='NEW':
        for q in ['c:86,30','w:1','c:897,757','w:3','c:700,400','w:.5']: a.do(q)
    elif c=='CLR':
        for q in ['c:23,175','c:700,400','w:.3','k:Control_L+a','w:.5','k:Control_L+k','w:1','c:630,502','w:1']: a.do(q)
    elif k=='X':
        x,y=v.split(',')
        for q in ['n:954,328','w:.7','k:Control_L+u','t:'+x,'k:Down','k:Control_L+u','t:'+y,'k:Return','w:.6','c:600,560','w:.5']: a.do(q)
    else: a.do(c)
for c in sys.argv[1:]: do(c)
# NEW = close the drawing window (no question asked) and open a blank one
