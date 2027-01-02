#!/usr/bin/env python3
"""mc.py - Mini-CAD commands on top of drive.py (same W and N settings).
usage: mc.py CMD...
  cubus kugel zyl kanton kantof ohne zylon cls neump ende   click that button
  GX+5 MZ-3 ...      click + or - of a value that many times (one short press each)
  GX=30 MY=-5 ...    set a value exactly (clicks, reads the picture, corrects)
  mp:X,Y             click at picture pixel X,Y (640x400 picture), e.g. after neump
  wait                wait until the program takes clicks again (the buttons do this themselves)
  ff:yes ff:no        fast forward (only while waiting for a drawing)
  k:Return w:SEC s:NAME ... any drive.py command"""
import re,sys,time,drive
B=['cubus','kugel','zyl','kanton','kantof','ohne','zylon','cls','neump','ende']
V=['GX','GY','GZ','MX','MY','MZ','A1','A2','A3']
HOLD=float(__import__('os').environ.get('HOLD','0.02'))
def click(x,y,t):
    drive.move(x,y); drive.press(1,t)
def value(n):
    import readv
    x,y=drive.pos(); drive.move(230,y); time.sleep(.4); drive.shot('_v'); v=readv.read(drive.D+'/shots/_v.png')[n]
    if v is None: sys.exit('cannot read '+n)
    return v
def setv(n,want):
    y=30*(V.index(n)+1)+14
    for turn in range(40):
        d=want-value(n)
        if d==0 and turn: return
        if d==0: drive.move(90,y); drive.press(1,HOLD); drive.move(135,y); drive.press(1,HOLD); time.sleep(.3); continue
        drive.move(90 if d>0 else 135,y)
        for i in range(max(1,int(abs(d)*.8))): drive.press(1,HOLD); time.sleep(.04)
        time.sleep(.3)
    sys.exit('could not set '+n)
def ready():
    import subprocess
    p=subprocess.run(['convert','xwd:-' if False else 'png:-','-format','%[fx:p{30,370}.g]','info:'],input=subprocess.run(['import','-display',drive.DISP,'-window','root','-crop','640x400+0+0','+repage','png:-'],capture_output=True,check=True).stdout,capture_output=True,check=True).stdout
    return float(p)>0.8
def wait(fast=True):
    if fast: ff('yes')
    t=time.time(); time.sleep(.5)
    while not ready():
        time.sleep(.5)
        if time.time()-t>240: ff('no'); sys.exit('still busy')
    if fast: ff('no'); time.sleep(.3)
    print('ready after %.1f s%s'%(time.time()-t,' (fast)' if fast else ''))
def ff(v):
    with open(drive.D+'/cmd','w') as f: f.write('hatari-option --fast-forward %s\n'%v)
for c in sys.argv[1:]:
    e=re.fullmatch(r'([GMA][XYZ123])=(-?\d+)',c)
    if e: setv(e[1],int(e[2])); continue
    m=re.fullmatch(r'([GMA][XYZ123])([+-])(\d+)',c)
    if c in B:
        click(15,30*(B.index(c)+1)+14,.03); time.sleep(.3)
        if c!='ende': wait()
    elif c=='real': drive.move(15,30*1+14); drive.press(1,.03); wait(False)
    elif m:
        y=30*(V.index(m[1])+1)+14
        drive.move(90 if m[2]=='+' else 135,y)
        for i in range(int(m[3])): drive.press(1,HOLD); time.sleep(.05)
    elif c.startswith('mp:'): click(*map(float,c[3:].split(',')),.03); wait()
    elif c=='wait': wait()
    elif c.startswith('ff:'): ff(c[3:])
    else: drive.do(c)
