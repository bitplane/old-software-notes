#!/usr/bin/env python3
# Exploring driver, run inside the box. d.py "c 10 20" "k Return" "t text" "m x y" "s name" "w 1.0"
import subprocess, sys, time, os
W='~/work/power-cadd'
os.environ['DISPLAY']=':293'
def x(*a): return subprocess.run(['xdotool',*map(str,a)],capture_output=True,text=True,timeout=20).stdout
win=x('search','--onlyvisible','--name','DOSBox').split()[-1]
for a in sys.argv[1:]:
    op,_,rest=a.partition(' ')
    if op=='m': px,py=rest.split(); x('mousemove','--window',win,px,py); time.sleep(.15)
    elif op=='c': px,py=rest.split(); x('mousemove','--window',win,px,py); time.sleep(.15); x('mousedown',1); time.sleep(.12); x('mouseup',1); time.sleep(.45)
    elif op=='k': x('key','--delay','90',*rest.split()); time.sleep(.35)
    elif op=='t': x('type','--delay','60','--',rest); time.sleep(.3)
    elif op=='w': time.sleep(float(rest))
    elif op=='s': subprocess.run(['import','-window',win,f'{W}/shots/{rest}.png'],timeout=20)
