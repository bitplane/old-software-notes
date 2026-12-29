#!/usr/bin/env python3
"""drv.py "tokens": KEY or KEY*N (X keysym), s:NAME shot, w:SEC, t:text"""
import sys,subprocess,time,os
W=os.path.expanduser('~/work/cpc-vectoria-3d')
def x(*a): return subprocess.run(['xdotool',*a],capture_output=True,text=True,timeout=20).stdout.strip()
win=x('search','--name','^Caprice32').split()[-1]; x('windowactivate','--sync',win)
def tap(k):
    x('keydown',k); time.sleep(.15); x('keyup',k); time.sleep(.6)
os.makedirs(W+'/sh',exist_ok=True)
for c in sys.argv[1].split():
    if c.startswith('s:'):
        time.sleep(1); subprocess.run(['import','-window',win,W+'/sh/%s.png'%c[2:]],check=True,timeout=30)
    elif c.startswith('w:'): time.sleep(float(c[2:]))
    elif c.startswith('t:'):
        for ch in c[2:]: tap(ch)
    else:
        k,_,n=c.partition('*')
        for i in range(int(n or 1)):
            if k=='plus': x('keydown','Shift_L'); time.sleep(.1); tap('equal'); x('keyup','Shift_L')
            else: tap(k)
