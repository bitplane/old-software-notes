# reopen.py NAME : from the snapshot of a freshly started program (no drawing), loads an F picture from the disk in the drive
from he import *
v=He(); v.start(); v.undump('ready'); v.mods=v.fire=0; v.held=None; v.start(); v.tick(2); v.fast=True
v.cmd(2,struct.pack('<BHHBH',0,0x1c,0x1c,1,0)+b'\x01')   # the drive sees a changed disk
v.tab(); v.m(*F['load']); v.tick(10); v.press(gap=14); v.tick(30); v.key('f',gap=20); v.type(sys.argv[1],9); v.key('ret'); v.tick(40); v.idle(9000); v.tick(60); v.shot('reopen-'+sys.argv[1]); v.quit()
