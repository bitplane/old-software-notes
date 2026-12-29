#!/usr/bin/env python3
"""pos.py - finds Athena's hollow-cross pointer on the hidden display; 'python3 -I pos.py' prints x y or none."""
import subprocess,io,os
import numpy as np
from PIL import Image
def grab():
    p=subprocess.run(['import','-display',':'+os.environ.get('ATHENA_DISPLAY','171'),'-window','root','-crop','640x400+0+0','+repage','png:-'],capture_output=True,check=True).stdout
    return np.array(Image.open(io.BytesIO(p)).convert('L'))>128
# outline pixels of the pointer (1 = differs from the background) and the pixels beside them that stay background
S="""
.....####.....
.....#..#.....
.....#..#.....
.....#..#.....
.....#..#.....
######..######
#............#
#............#
######..######
.....#..#.....
.....#..#.....
.....#..#.....
.....#..#.....
.....####.....""".split()
T=np.array([[c=='.' for c in r] for r in S])
M=np.array([[ (4<=y<=9 or 4<=x<=9) for x in range(14)] for y in range(14)])
# A GEM pointer: black outline (O) with a white halo (H) round it; its inside lets the background through
O=np.array([[c=='#' for c in r] for r in S])
P=np.zeros((16,16),bool)
for y in range(14):
    for x in range(14):
        if (4<=x<=9) or (4<=y<=9):   # the plus, outline and inside
            if S[y][x]=='#' or (5<=x<=8) or (5<=y<=8): P[y+1,x+1]=True
H=np.zeros((16,16),bool)
for y in range(16):
    for x in range(16):
        H[y,x]=not P[y,x] and P[max(0,y-1):y+2,max(0,x-1):x+2].any()
Ob=np.pad(O,1)
def find(a):
    W=np.lib.stride_tricks.sliding_window_view(np.pad(a,8),(16,16))
    score=(~W&Ob).sum(axis=(2,3))+(W&H).sum(axis=(2,3))
    y,x=np.unravel_index(score.argmax(),score.shape)
    return (int(x),int(y)) if score[y,x]>=Ob.sum()+H.sum()-14 else None
if __name__=='__main__': print(find(grab()))
