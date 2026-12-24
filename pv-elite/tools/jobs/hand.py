import pv,pvlib
def slow(a,b):
    n=max(1,int(max(abs(a),abs(b))/7)); px0=py0=0
    for i in range(1,n+1):
        s=i/n; s=s*s*(3-2*s); x,y=round(a*s),round(b*s); T.XTestFakeRelativeMotionEvent(dpy(),x-px0,y-py0,0); X.XFlush(dpy()); px0,py0=x,y; time.sleep(.011)
    time.sleep(.15)
_typ=pv.typ
def styp(t):
    for ch in t: _typ(ch); time.sleep(.09)
_T0=time.time()
def lap(s): print(f'{time.time()-_T0:6.1f} {s}',flush=True)
def hand(): pv.rel=slow; pvlib.typ=styp
