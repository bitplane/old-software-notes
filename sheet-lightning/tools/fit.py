"finds how the screen shows a point, from a picture and its design: scale and place, by the red dots"
import sys,math; sys.path.insert(0,'.'); import numpy as np,sheetlightning as s
from PIL import Image,ImageDraw
def lines(d): return [l for p in d['parts'] for l in s.wire(p)]
def proj(v,k): c,ox,oy,cx,cy=k; return ox+(v[1]-v[0])*c*cx, oy+(v[0]+v[1])*c*cy-v[2]*c
def draw(L,k):
    m=Image.new('1',(640,480)); g=ImageDraw.Draw(m)
    for a,b in L: g.line([tuple(round(t) for t in proj(a,k)),tuple(round(t) for t in proj(b,k))],fill=1)
    return np.array(m)
def grow(m,n=1):
    r=m.copy()
    for i in range(-n,n+1):
        for j in range(-n,n+1): r|=np.roll(np.roll(m,i,0),j,1)
    return r
def red(fn):
    a=np.array(Image.open(fn).convert('RGB')).astype(int); return (a[...,0]>150)&(a[...,1]<90)&(a[...,2]<90)
def agree(m,r): # shares of dots that have a partner within one dot
    r=r.copy(); r[:33]=0; r[:,:108]=0; return (m&grow(r)).sum()/max(1,m.sum()),(r&grow(m)).sum()/max(1,r.sum())
