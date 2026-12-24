#!/usr/bin/env python3
# keep-pixels.py - ask the hidden X server to keep the pixels of covered windows (Composite, automatic redirection), for the root and for
# Wine desktop windows. Without it, what a menu or box covered in an OpenGL window turns black. It also lifts DesignCAD's
# small option boxes above its main window, where Wine leaves some of them behind it. Sleeps between looks; ends with the display.
import ctypes as C,time,sys
X=C.CDLL("libX11.so.6"); XC=C.CDLL("libXcomposite.so.1")
X.XOpenDisplay.restype=C.c_void_p; X.XOpenDisplay.argtypes=[C.c_char_p]; X.XDefaultRootWindow.restype=C.c_ulong; X.XDefaultRootWindow.argtypes=[C.c_void_p]
X.XQueryTree.argtypes=[C.c_void_p,C.c_ulong]+[C.c_void_p]*4; X.XFree.argtypes=[C.c_void_p]; X.XSync.argtypes=[C.c_void_p,C.c_int]
X.XFetchName.argtypes=[C.c_void_p,C.c_ulong,C.c_void_p]
XC.XCompositeRedirectSubwindows.argtypes=[C.c_void_p,C.c_ulong,C.c_int]
X.XGetWindowAttributes.argtypes=[C.c_void_p,C.c_ulong,C.c_void_p]; X.XRaiseWindow.argtypes=[C.c_void_p,C.c_ulong]
H=C.CFUNCTYPE(C.c_int,C.c_void_p,C.c_void_p); h=H(lambda d,e:0); X.XSetErrorHandler(h)
d=X.XOpenDisplay(b":261"); root=X.XDefaultRootWindow(d); done=set()
def kids(w):
    r,p,l,n=C.c_ulong(),C.c_ulong(),C.POINTER(C.c_ulong)(),C.c_uint()
    if not X.XQueryTree(d,w,C.byref(r),C.byref(p),C.byref(l),C.byref(n)): return []
    k=[l[i] for i in range(n.value)]
    if n.value: X.XFree(l)
    return k
def name(w):
    s=C.c_char_p(); X.XFetchName(d,w,C.byref(s)); return (s.value or b"").decode("latin1")
def go(w):
    if w not in done: XC.XCompositeRedirectSubwindows(d,w,0); X.XSync(d,0); done.add(w); print("kept",hex(w),flush=True)
go(root)
def seen(w):
    b=(C.c_int*40)(); return X.XGetWindowAttributes(d,w,b) and b[23]==2 and b[2]>30 and b[3]>30
n=0
while True:
    if n%4==0:
        for a in kids(root):
            for w in [a]+kids(a):
                if "Wine Desktop" in name(w): go(w)
    n+=1
    for desk in done-{root}:
        k=[w for w in kids(desk) if seen(w)]; m=[i for i,w in enumerate(k) if name(w).startswith("DesignCAD 3D MAX - ")]
        if m:
            for w in k[:m[-1]]:
                if name(w) and not name(w).startswith("DesignCAD 3D MAX - "): X.XRaiseWindow(d,w)
            X.XSync(d,0)
    time.sleep(.3)
