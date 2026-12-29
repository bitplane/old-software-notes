#!/usr/bin/env python3
"""f.py - a.py plus: P:x,y Select at paper mm; C:x,y Ctrl+Select; J:x,y Adjust at mm; N:x,y Menu at mm; G:x1,y1,x2,y2 drag at mm
S:name picture of the screen; CLR select all + delete; SEL = click the Select arrow"""
import sys,time,a
def px(x,y): return (round(1+5*x), round(41+5*(297-y)))
def do(c):
    k,_,v=c.partition(':')
    if k in ('P','J','N'):
        p=px(*map(float,v.split(','))); a.do({'P':'c','J':'a','N':'n'}[k]+':%d,%d'%p); a.do('w:.5')
    elif k=='C':
        p=px(*map(float,v.split(','))); a.move(*p); a.raw('Control_L',1); time.sleep(.2); a.press(1,.1); time.sleep(.3); a.raw('Control_L',0); a.do('w:.5')
    elif k=='H':   # hold Select for 0.6 s at paper mm
        a.move(*px(*map(float,v.split(',')))); a.btn(1,1); time.sleep(.6); a.btn(1,0); a.do('w:.6')
    elif k=='G':
        q=list(map(float,v.split(','))); a.do('g:%d,%d,%d,%d'%(px(*q[:2])+px(*q[2:]))); a.do('w:.6')
    elif k=='T':   # transform submenu box N (0 Mirror .. 7 Step)
        y=370+20*int(v)
        for q in ['k:Escape','n:400,300','w:.5','m:440,370','m:473,370','w:.5','m:560,%d'%y,'w:.3','m:640,%d'%y,'w:.8']: a.do(q)
    elif c=='CLR':
        for q in ['c:23,175','c:700,400','w:.3','k:Control_L+a','w:.6','k:Control_L+k','w:1.2','c:630,502','w:1','k:Control_L+z','w:.3']: a.do(q)
    elif k=='S': a.do('w:.8'); a.do('s:'+v)
    else: a.do(c)
for c in sys.argv[1:]: do(c)
