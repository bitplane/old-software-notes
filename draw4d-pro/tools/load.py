import os
import subprocess, sys, time, os
W=os.path.expanduser('~/work/draw4d-pro'); J=W+'/amiga'
def d(*a): subprocess.run(['python3',J+'/d3.py','161',*a],check=True)
def px(x,y): return subprocess.run(['import','-display',':161','-window','root','-crop','1x1+%d+%d'%(x,y),'-depth','8','rgb:-'],capture_output=True,check=True).stdout
BG=bytes([0x66,0x88,0xaa])
BS=['BackSpace']*16+['Delete']*16
d('drag:3:150,48:130,78','sleep:5')
if px(600,90)!=BG and px(700,100)!=BG: d('135,112,1','sleep:4')
d('160,130,1','sleep:2','330,268,1',*BS,'@'+sys.argv[1],'sleep:1','150,286,1','sleep:4')
if px(600,90)!=BG and px(700,100)!=BG: print('requester after load:',sys.argv[1]); d('shot:loaderr','135,112,1','sleep:2')
