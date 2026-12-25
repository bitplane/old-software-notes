"""rec.py OUT - records the PC's 640x480 screen (shown twice as large on the hidden display :611) at 30 pictures a second: OUT.pkl holds [(time, zlib grey picture)], only those that differ. Stops when its input is closed"""
import sys,os,time,zlib,pickle,threading,ctypes
sys.path.insert(0,os.path.expanduser('~/tmp/pc-dogs-learn/tools')); os.environ['DISPLAY']=':611'
import numpy as np, dogs
go=[1]; threading.Thread(target=lambda:(sys.stdin.read(),go.clear()),daemon=True).start()
F=[]; last=None; n=0; t0=time.time(); late=0
while go:
    i=dogs.X.XGetImage(dogs.d,dogs.X.XDefaultRootWindow(dogs.d),0,0,1280,960,0xffffffff,2); c=i.contents; t=time.time()
    a=np.frombuffer(ctypes.string_at(c.data,c.bytes_per_line*c.height),np.uint8).reshape(c.height,c.bytes_per_line)[::2,1:1280*4:8].copy(); dogs.X.XDestroyImage(i)
    if last is None or (a!=last).any(): F.append((t,zlib.compress(a.tobytes(),1))); last=a
    n+=1; w=t0+n/30-time.time()
    if w>0: time.sleep(w)
    else: late+=1
pickle.dump(F,open(sys.argv[1]+'.pkl','wb')); print('recorded',len(F),'pictures that differ, late',late,'of',n)
