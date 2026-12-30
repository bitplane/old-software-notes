# go.py - closed-loop pointer for ZPCAD in Hatari.
# Atari pointer = X pointer (window coordinates) + an offset that only changes when the Atari pointer hits a screen edge
# or the program moves it. The offset is measured by nudging the pointer and comparing two screen grabs.
# go.py STEP...  STEP = X,Y (go + left click) | rX,Y (right click) | mX,Y (move) | dX,Y (double click) | dr X,Y
#                       k:KEY | t:TEXT | w:SEC | s:NAME (screen to shots/NAME.png)
import sys, os, time
from drive import X, T, P, d, D, btn, ctypes, do, pos, save
from PIL import Image, ImageChops
class XImage(ctypes.Structure):
    _fields_ = [
        ("width", ctypes.c_int), ("height", ctypes.c_int),
        ("xoffset", ctypes.c_int), ("format", ctypes.c_int),
        ("data", ctypes.c_void_p), ("byte_order", ctypes.c_int),
        ("bitmap_unit", ctypes.c_int), ("bitmap_bit_order", ctypes.c_int),
        ("bitmap_pad", ctypes.c_int), ("depth", ctypes.c_int),
        ("bytes_per_line", ctypes.c_int), ("bits_per_pixel", ctypes.c_int),
    ]

X.XDefaultRootWindow.argtypes = [P]
X.XDefaultRootWindow.restype = ctypes.c_ulong
X.XGetImage.argtypes = [P, ctypes.c_ulong, ctypes.c_int, ctypes.c_int,
                        ctypes.c_uint, ctypes.c_uint, ctypes.c_ulong, ctypes.c_int]
X.XGetImage.restype = ctypes.POINTER(XImage)
X.XDestroyImage.argtypes = [ctypes.POINTER(XImage)]
root = X.XDefaultRootWindow(d)

def grab():
    frame = X.XGetImage(d, root, 100, 100, 640, 400, ctypes.c_ulong(-1), 2)
    if not frame:
        raise RuntimeError("Could not read the Atari display")
    try:
        raster = frame.contents
        if raster.bits_per_pixel != 32 or raster.byte_order != 0:
            raise RuntimeError("Expected the job display's little-endian 32-bit X image")
        pixels = ctypes.string_at(raster.data, raster.bytes_per_line * 400)
        return Image.frombytes("RGB", (640, 400), pixels, "raw", "BGRX",
                               raster.bytes_per_line, 1).convert("L")
    finally:
        X.XDestroyImage(frame)

def xw(x,y):
    T.XTestFakeMotionEvent(d,-1,100+x,100+y,0); X.XFlush(d)
def here(): return tuple(int(v) for v in pos())
def slide(x,y):
    x0,y0=here(); n=max(1,int(max(abs(x-x0),abs(y-y0))//6))
    for i in range(1,n+1): xw(round(x0+(x-x0)*i/n),round(y0+(y-y0)*i/n)); time.sleep(.012)
    save(x,y)
    time.sleep(.15)
def sweep():
    # both corners, so that the offset becomes zero
    for p in ((639,399),(1,1),(639,399),(320,200)): slide(*p); time.sleep(.1)
def locate():
    x0,y0=here()
    for nx,ny in ((8,0),(-8,0),(0,8),(0,-8),(-24,-24),(24,24)):
        if not (0<x0+nx<640 and 0<y0+ny<400): continue
        a=grab(); slide(x0+nx,y0+ny); b=grab(); slide(x0,y0)
        df=ImageChops.difference(a,b); df.paste(0,(0,0,640,16))
        bb=df.getbbox()
        if bb and bb[2]-bb[0]<60 and bb[3]-bb[1]<60:
            x,y=(bb[0]+bb[2])/2-nx/2, (bb[1]+bb[3])/2-ny/2
            if bb[2]-bb[0]-abs(nx)<20: x,y=x-6,y-7    # small shape: the arrow (panel, forms), its tip is the hot spot
            return (x,y)
    return None
def goto(tx,ty):
    p=None
    for tries in range(5):
        p=locate()
        if not p: sweep(); continue
        x0,y0=here(); nx,ny=round(tx-(p[0]-x0)),round(ty-(p[1]-y0))
        if abs(nx-x0)<=3 and abs(ny-y0)<=3: return p
        if os.environ.get('TRACE'): print('at',p,'X',(x0,y0),'to',(nx,ny))
        if not (1<=nx<=638 and 1<=ny<=398): sweep(); continue
        slide(nx,ny)
    print('pointer not placed at',tx,ty,p); return p
def button(b,t=.4):
    x0,y0=here(); xw(x0+1,y0); time.sleep(.05); xw(x0,y0); time.sleep(.3); btn(b,1); time.sleep(t); btn(b,0); time.sleep(.6)
def run_steps(steps):
    for s in steps:
        if s.startswith(('k:','t:','w:')) or s in('down','up'): do(s); time.sleep(.3)
        elif s.startswith('s:'): grab().save(f'{D}/shots/{s[2:]}.png')
        elif s=='sweep': sweep()
        else:
            mode=s[0] if s[0] in 'rmd' else 'l'
            x,y=map(int,s.lstrip('rmd').split(',')); goto(x,y)
            if mode=='l': button(1)
            elif mode=='r': button(3)
            elif mode=='d': button(1,.08); button(1,.08)

if __name__ == "__main__":
    run_steps(sys.argv[1:])
