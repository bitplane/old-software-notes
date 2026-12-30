#!/usr/bin/env python3
"""Keep every window of display :336 in its own pixmap, so the 3D view isn't blacked out where a menu or dialog was."""
import ctypes, signal
X, C = ctypes.CDLL("libX11.so.6"), ctypes.CDLL("libXcomposite.so.1")
X.XOpenDisplay.restype = ctypes.c_void_p; X.XDefaultRootWindow.restype = ctypes.c_ulong
X.XDefaultRootWindow.argtypes = X.XSync.argtypes = [ctypes.c_void_p, ][:1]
d = X.XOpenDisplay(b":336"); r = X.XDefaultRootWindow(d)
C.XCompositeRedirectSubwindows.argtypes = [ctypes.c_void_p, ctypes.c_ulong, ctypes.c_int]
C.XCompositeRedirectSubwindows(d, r, 0)
X.XSync.argtypes = [ctypes.c_void_p, ctypes.c_int]; X.XSync(d, 0)
print("redirected", flush=True); signal.pause()
