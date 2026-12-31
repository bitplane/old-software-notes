"""Restart VU-3D for every file, load it (data files by VU-3D's Load, screens by LOAD "" SCREEN$), check memory, picture."""
import sys, shutil, os
from lib import *
import vu3d
STORED='full disp rotone rottwo viewmag viewsmall near far hidden lightal lightac lightar lightcc lightbr'.split()
F=os.environ['OC']+'/programs/zx-vu-3d/new/testdata/fine'
def screenfile(name):
    start('--tape',W+'/out/'+name+'.tzx')
    press('j',0.2,0.5)
    for i in range(2):
        xdo('keydown','Control_L'); time.sleep(.12); press('p',.15,.1); xdo('keyup','Control_L'); time.sleep(.3)
    xdo('keydown','Shift_L'); time.sleep(.1); xdo('keydown','Control_L'); time.sleep(.15); xdo('keyup','Control_L'); xdo('keyup','Shift_L'); time.sleep(.3)
    press('i',0.15,0.4); press('Return',after=5); wait_still(2,30)
    if os.path.exists(W+'/chk.szx'): os.replace(W+'/chk.szx',W+'/chk.old')
    picture(name)
    fdialog('F2','chk.szx')
    d=open(W+'/chk.szx','rb').read(); p=8; page=None
    while p<len(d):
        tag=d[p:p+4]; n=struct.unpack_from('<I',d,p+4)[0]; b=d[p+8:p+8+n]; p+=8+n
        if tag==b'RAMP' and b[2]==5: page=zlib.decompress(b[3:]) if b[0]&1 else b[3:]
    t=open(W+'/out/'+name+'.tzx','rb').read()
    i=t.index(b'\x10',11+19); data=t[i+5:][1:6913]
    note('REOPEN',name,'screen third 1-2 differ in',sum(a!=b for a,b in zip(page[:4096],data[:4096])),'bytes; attributes rows 0-19 differ in',sum(a!=b for a,b in zip(page[6144:6784],data[6144:6784])))
def datafile(name):
    stored=name in STORED
    data=dict(vu3d.files(W+'/out/'+name+'.tzx'))[name]
    start('--snapshot',W+'/fresh.szx','--tape',W+'/out/'+name+'.tzx'); waitfor('Create a new',20)
    menu(2); waitfor('File name')
    for ch in name: press(ch,0.12,0.25)
    press('Return',after=1.5); waitfor('MAIN MENU',120); time.sleep(0.5)
    if os.path.exists(W+'/chk.szx'): os.replace(W+'/chk.szx',W+'/chk.old')
    fdialog('F2','chk.szx'); diff=sum(a!=b for a,b in zip(mem(W+'/chk.szx'),data))
    menu(6); time.sleep(3)
    if 'ROT' not in screen():
        wait_still(3,60)
    if 'ROT' not in screen():
        picture(name); note('REOPEN',name,'memory differs in',diff,'; Display says:',' / '.join(screen().split('\n'))); return
    wait_still(2,200)
    if not stored:
        turn(4,4)
        if name not in ('big','full'): dtap('m',4)
    wait_still(3,200); picture(name); note('REOPEN',name,'memory differs in',diff,';',dbar())
if __name__=='__main__':
    xvfb()
    try:
        for name in sys.argv[1:]:
            try:
                (screenfile if name.startswith('keep') else datafile)(name)
                shutil.copy(W+'/pics/'+name+'.png',F+'/pictures/'+name+'.png'); shutil.copy(W+'/out/'+name+'.tzx',F+'/'+name+'.tzx')
            except (SystemExit,AssertionError,Exception) as e:
                note('REOPEN FAIL',name,repr(e)[:500]); picture('fail-'+name)
    finally: end()
