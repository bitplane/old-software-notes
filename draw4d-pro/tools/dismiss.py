import os
import subprocess
def px(x,y): return subprocess.run(['import','-display',':161','-window','root','-crop','1x1+%d+%d'%(x,y),'-depth','8','rgb:-'],capture_output=True,check=True).stdout
BG=bytes([0x66,0x88,0xaa])
if any(px(x,y)!=BG for x,y in ((200,80),(300,95),(420,85))):
    print('requester: dismissed'); subprocess.run(['python3',os.path.expanduser('~/work/draw4d-pro/amiga/d3.py'),'161','135,112,1','sleep:3'])
