#!/usr/bin/env python3
# mkedit.py OUTFILE - EDIT.ASC, a starting drawing for trying the editing commands (lines, circles, texts, a point, corners)
import sys
def li(x,y,x1,y1,l=1,p=3,s='Vo'): return [f'LI,{l},{p},{s}',f'x={x},y={y},x1={x1},y1={y1}']
def kr(xm,ym,r,l=1): return [f'KR,{l},3,Vo',f'xm={xm},ym={ym},r={r},aw=0,ew=360',f'x1={xm+r},y1={ym},x2={xm+r},y2={ym},g=3']
def te(x,y,t,th=8): return [f'TE,1,3,Vo',f'x1={x},y1={y},th={th},tw=0',t]
def pu(x,y,n): return ['PU,1,3,Vo',f'x={x},y={y},nr={n}']
H=['M,1,1','D,4,Q','x0=0,y0=0']
d=(li(20,180,80,180)+kr(120,180,16)+te(160,176,'LOESCH')+pu(230,180,1)
 +li(20,140,100,140)+kr(150,130,20)+li(190,140,270,140)
 +li(20,90,100,90)+li(80,60,80,120)+li(130,90,170,90)+li(200,60,200,110)
 +li(20,20,80,20)+li(20,20,20,50)+li(100,20,160,20)+li(100,20,100,50)
 +li(230,20,270,20)+li(270,20,270,50)+li(270,50,230,20)+te(232,55,'ABC'))
open(sys.argv[1],'wb').write(''.join(l+'\r\n' for l in H+d).encode('cp437'))
