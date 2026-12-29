# pop.py N [WAIT]: picks entry N (0 = Main Menu, separators count) of the pop-up menu on screen
import os,subprocess,sys
import numpy as np
from PIL import Image
W=os.path.expanduser('~/work/tbxcad-atari'); T='~/oldcad-data/programs/tbxcad-atari/new/notes/tools'
def d(*a): subprocess.run(['bash',T+'/d.sh',*a],check=True)
def find():
    subprocess.run(['import','-display',':177','-window','root','-crop','640x400+0+0','+repage','-depth','8',W+'/run/now.png'],check=True)
    a=(np.array(Image.open(W+'/run/now.png').convert('L'))>128).astype(np.int8)
    t=(np.array(Image.open(W+'/run/tpl.png').convert('L'))>128).astype(np.int8)
    v=np.lib.stride_tricks.sliding_window_view(a,t.shape)
    m=(v!=t).mean(axis=(2,3)); m=np.minimum(m,1-m); m[:4]=1
    y,x=np.unravel_index(m.argmin(),m.shape); return x,y,float(m[y,x])
d('home','w:1','m:40,40','w:1.5'); x,y,s=find()
if s>0.12: print('no pop-up',s); sys.exit(0)
print('pop-up',x,y,round(s,3))
d(f'c:{x+25},{y+4+16*int(sys.argv[1])}','w:'+(sys.argv[2] if len(sys.argv)>2 else '3'))
