#!/usr/bin/env python3
"""Drive Vectoria 3D in Caprice32 (inside the box, DISPLAY set):  vec.py "g 676 312; r; s disk; t rect1; w 8"
g X Y = move pointer to screenshot pixel; m N = go to menu entry N (0 = title, 11 = fin) and press Return; r = Return;
t TEXT = type text (no Return); k KEY = tap an X key; w N = wait N s; s NAME = save shots/NAME.png"""
import sys, subprocess, time, os
from PIL import Image, ImageChops
def x(*a): return subprocess.run(['xdotool',*a],capture_output=True,text=True).stdout.strip()
win = x('search','--name','^Caprice32').split()[-1]
x('windowactivate','--sync',win)
def tap(k): x('keydown',k); time.sleep(.09); x('keyup',k); time.sleep(.2)
def grab(p='/tmp/vec.png'):
    subprocess.run(['import','-window',win,p],check=True); return Image.open(p).convert('L')
def find():
    for d,back in (('Right','Left'),('Left','Right')):
        a=grab(); tap(d); time.sleep(.6); b=grab()
        box=ImageChops.difference(a,b).crop((0,0,768,462)).getbbox()
        if box:
            tap(back); time.sleep(.6)
            w=box[2]-box[0]
            cx = box[0]+4 if d=='Right' else box[2]-5
            return cx, (box[1]+box[3])//2
        time.sleep(1)
    raise SystemExit('pointer not found')
def goto(tx,ty):
    for _ in range(7):
        cx,cy=find(); nx=round((tx-cx)/10.67); ny=round((ty-cy)/10)
        if not nx and not ny: return cx,cy
        for i in range(abs(nx)): tap('Right' if nx>0 else 'Left')
        for i in range(abs(ny)): tap('Down' if ny>0 else 'Up')
        time.sleep(1)
    print('goto stopped at',cx,cy,'wanted',tx,ty); return cx,cy
os.makedirs(os.path.expanduser('~/work/cpc-vectoria-3d/shots'),exist_ok=True)
for c in sys.argv[1].split(';'):
    op,_,arg=c.strip().partition(' ')
    if op=='g': goto(*map(int,arg.split()))
    elif op=='m': goto(676,90+32*int(arg)); tap('Return'); time.sleep(5)
    elif op=='r': tap('Return'); time.sleep(4)
    elif op=='t':
        for ch in arg: tap({' ':'space','.':'period','-':'minus'}.get(ch,ch))
    elif op=='k': tap(arg); time.sleep(1)
    elif op=='w': time.sleep(float(arg))
    elif op=='s': grab(os.path.expanduser('~/work/cpc-vectoria-3d/shots/%s.png'%arg))
