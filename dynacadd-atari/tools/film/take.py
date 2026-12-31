#!/usr/bin/env python3
"""take.py AVI LOG [LAST]   draws the bell from the parameters box on; each cue of the narration is marked in the log.
Stops after cue LAST if given."""
import sys
sys.path.insert(0,'~/work/dynacadd-atari/tools')
from emu import *
last=sys.argv[3] if len(sys.argv)>3 else 'zz'
e=Emu(sys.argv[1],sys.argv[2]); cur=''
def cue(n):
    global cur
    if cur: e.wait(.3); e.shot('c'+cur)
    if cur>=last: e.note(a='end'); sys.exit()
    cur=n; e.note(a='cue',c=n); print(n,e.avi.n(),flush=True)
def do(*l):
    for c in l: e.do(c)
def calc(x,y,v):   # a number icon, then the figures are pressed on the program's calculator
    keys={'0':(30,250),'.':(62,250),'1':(30,226),'2':(62,226),'3':(94,226),'4':(30,201),'5':(62,201),'6':(94,201),'7':(30,178),'8':(62,178),'9':(94,178)}
    e.move(x,y); e.click(); e.wait(1.2); e.note(a='calc',v=v)
    for ch in v: e.move(*keys[ch]); e.click(); e.wait(.35)
    e.move(128,298); e.click(); e.wait(1.5)
def home():
    e.note(a='home0'); e.home(); e.wait(.4); e.note(a='home1',x=e.p[0],y=e.p[1])
def until(f,what,limit=900):
    n=e.avi.n()
    while not f():
        e.wait(.5)
        if e.avi.n()-n>limit*FPS: e.shot('stuck'); sys.exit(what)
def loc(p):   # Return opens the box, the place is typed, Return
    e.key('Return'); e.wait(.9); e.typ(p); e.wait(.4); e.key('Return'); e.wait(.9)
home(); do('c:320,288','w:3')
cue('02a'); do('m:260,60','w:.5')
cue('02b'); do('c:175,128','w:2','t:BELL','w:.4','k:Return','w:2.5')
cue('02c'); do('c:175,160','w:2','t:SHEET','w:.4','k:Return','w:2.5')
cue('02d'); do('c:128,208','w:.5','m:365,224','w:.5','c:175,352','w:3','k:F8','w:3')
cue('03a'); do('i:16,54','i:48,109')
cue('03b'); do('c:16,234','w:1.2','c:170,193','w:1.2'); loc('9,5.5')
cue('03c'); loc('1.5,3'); loc('17,18'); do('w:1')
cue('03d'); do('i:48,109','c:16,234','w:1.2','c:266,225','w:1.2'); loc('25.5,7'); loc('17.5,2'); loc('33.5,20'); do('w:1')
cue('04a'); do('c:82,78','w:8')
cue('04b'); do('m:262,250','w:.4','m:505,240','w:.4')
cue('05a'); do('i:16,31','i:48,109')
cue('05b'); loc('6,0,0')
cue('05c'); [loc(p) for p in('5.8,0,.6','4.7,0,1.8','4,0,3.6')]
cue('05d'); [loc(p) for p in('3.6,0,5.6','3.2,0,7.2','2.3,0,8.2','1,0,8.6')]
cue('05e'); [loc(p) for p in('1,0,10','.05,0,10')]; do('c:300,350,3','w:1.5')
cue('06a'); do('i:112,31','i:16,181')
cue('06b'); calc(16,234,'360'); assert e.lit(16,234),'angle'
cue('06c'); calc(48,234,'16'); assert e.lit(48,234),'copies'
cue('06d'); do('c:48,312','w:3','c:300,350,3','u:16,360')
cue('06e'); loc('0,0,0'); loc('0,0,10')
cue('06f'); do('c:300,350,3'); e.note(a='wait0')
e.wait(5); until(lambda:e.lit(16,312),'revolve does not end',400); e.note(a='wait1')
cue('07a'); do('w:1')
cue('07b'); do('m:200,120','w:.5','m:520,150','w:.5')
cue('08a'); do('i:16,54','c:112,181'); e.wait(3); assert e.lit(112,181),'hidden not started'; e.note(a='wait0')
until(lambda:not e.lit(112,181),'hidden lines do not end',900); e.note(a='wait1')
cue('08b'); do('m:380,360','w:2')
cue('09a'); do('c:82,78','w:5')
cue('09b'); do('i:16,31','i:48,157','w:1'); calc(16,234,'.75'); calc(48,234,'.75')
cue('09c'); do('i:80,31','i:80,109'); loc('3,5.5'); loc('15,5.5'); loc('9,4'); do('w:1','c:400,350,3','w:4')
cue('09d'); do('i:112,109'); loc('15,5.5'); loc('10,15.5'); loc('16.3,10'); do('w:1','c:400,350,3','w:4')
cue('10a'); do('i:16,31','i:48,157','c:16,282','w:3','t:FERRY BELL','w:1','k:KP_Enter','w:2'); loc('13,.8'); do('w:2','i:16,31','w:1')
cue('11a'); home(); do('m:122,60','m:122,0','w:3','m:150,27','w:1','c:150,27','w:4','c:270,247','w:10')
cue('11b'); do('m:240,150','w:2','m:500,180','w:4')
cue('11c'); do('m:380,370','w:6')
cue('end')
e.note(a='end')
