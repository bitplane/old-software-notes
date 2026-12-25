#!/usr/bin/env python3
"""compare.py NAME... - draws drawings/NAME with the reader and counts how far its lines are from the screen pictures shots/NAME-VIEW.png."""
import sys,os,importlib.util,glob
from PIL import Image,ImageFilter,ImageChops
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sp=importlib.util.spec_from_file_location('r',H+'/tools/3d-editor.py'); r=importlib.util.module_from_spec(sp); sp.loader.exec_module(r)
def ink(im): return im.convert('L').point(lambda v:255 if v<128 else 0)
def grow(i): return i.filter(ImageFilter.MaxFilter(3))
def count(i): return i.histogram()[255]
def differ(s,v,f):
    "dots on the screen, dots in my picture, those that only one of them has"
    out=f'{H}/shots/mine.png'; r.picture(s,v,out); a,b=ink(Image.open(f)),ink(Image.open(out))
    return count(a),count(b),count(ImageChops.subtract(a,grow(b))),count(ImageChops.subtract(b,grow(a)))
if __name__=='__main__':
    for n in sys.argv[1:]:
        s=r.Scene(open(f'{H}/drawings/{n},050','rb').read())
        for f in sorted(glob.glob(f'{H}/shots/{n}-*.png')):
            v=f[:-4].rsplit('-',1)[1]
            if v in('xy','yz','xz','iso','persp'): print('%-10s %-6s screen %5d mine %5d  only on screen %4d  only in mine %4d'%((n,v)+differ(s,v,f)))
