"""restart, load bell.tzx in VU-3D again and picture it"""
import os
os.environ['TAPE']='~/work/zx-vu-3d/combo.tzx'
from vu import *
start(); press('2'); press('Return',after=1.5)
for ch in 'bell': press(ch,after=0.4)
press('Return',after=2); waitfor('MAIN MENU',120); press('6'); press('Return',after=2); wait_still(4)
turn(77,'7'); wait_still(3)
while dmag()<2.6: tapw('m',timeout=25); wait_still(2)
wait_still(5); grab().resize((640,480),0).save(W+'/testdata/bell.png'); print(bar())
quit_fuse()
