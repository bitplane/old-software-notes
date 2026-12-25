#!/usr/bin/env python3
"""where.py FILE - an Easy Draft drawing as places: every line, board, circle and arc from its start to its end, in dots of the whole sheet (640 across), objects put where they belong"""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dump import read,decode,encode
h,I=read(sys.argv[1]); k=640/h['across']; O=h['objects']; x0,y0=O[0][:2]; x,y=x0,y0; n=0; main=None; f=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')
print('start',x0,y0,'dots to a foot',k)
for a,l,c,t in I:
    dx,dy=(q*k for q in decode(a,l))
    if t==0 and n: main=(x,y); ox,oy=O[n][0]-x0,O[n][1]-y0; far=encode(ox,oy)[1]; m=O[n][3]*k/far; x,y=x0+ox*m,y0+oy*m; print('object',O[n][4],f(x),f(y))
    if t==0: n+=1
    if t==6: x,y=main; print('end of object')
    if c: print(f'  type {t:g} colour {c:g}: {f(x)},{f(y)} to {f(x+dx)},{f(y+dy)}   {f(abs(dx)/k)} by {f(abs(dy)/k)} ft')
    x+=dx; y+=dy
