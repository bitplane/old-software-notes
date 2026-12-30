"""g.py - mouse, keys and pictures of the hidden display. python3 g.py 'code using g'"""
import ctypes,os,sys,time
from PIL import Image
W=os.path.expanduser('~/work/home-plan-dos')
os.environ['DISPLAY']=':322'
X=ctypes.CDLL('libX11.so.6');T=ctypes.CDLL('libXtst.so.6')
X.XOpenDisplay.restype=ctypes.c_void_p;X.XDefaultRootWindow.argtypes=[ctypes.c_void_p];X.XDefaultRootWindow.restype=ctypes.c_ulong
X.XSync.argtypes=[ctypes.c_void_p,ctypes.c_int]
X.XStringToKeysym.restype=ctypes.c_ulong;X.XStringToKeysym.argtypes=[ctypes.c_char_p]
X.XKeysymToKeycode.argtypes=[ctypes.c_void_p,ctypes.c_ulong];X.XKeysymToKeycode.restype=ctypes.c_ubyte
class XI(ctypes.Structure):_fields_=[('w',ctypes.c_int),('h',ctypes.c_int),('xo',ctypes.c_int),('fmt',ctypes.c_int),('data',ctypes.c_void_p),('bo',ctypes.c_int),('bu',ctypes.c_int),('bbo',ctypes.c_int),('bp',ctypes.c_int),('depth',ctypes.c_int),('bpl',ctypes.c_int),('bpp',ctypes.c_int)]
X.XGetImage.restype=ctypes.POINTER(XI)
X.XGetImage.argtypes=[ctypes.c_void_p,ctypes.c_ulong]+[ctypes.c_int]*2+[ctypes.c_uint]*2+[ctypes.c_ulong,ctypes.c_int]
X.XFree.argtypes=[ctypes.c_void_p]
T.XTestFakeRelativeMotionEvent.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_ulong]
T.XTestFakeMotionEvent.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_ulong]
T.XTestFakeButtonEvent.argtypes=[ctypes.c_void_p,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]
T.XTestFakeKeyEvent.argtypes=[ctypes.c_void_p,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]
libc=ctypes.CDLL(None);libc.free.argtypes=[ctypes.c_void_p]
KP={'KP_6':85,'KP_4':83,'KP_2':88,'KP_8':80,'KP_*':63}
CH={' ':'space','\\':'backslash','-':'minus','=':'equal',"'":'apostrophe','.':'period',',':'comma','/':'slash','+':'KP_Add','[':'bracketleft'}
class G:
    def __init__(s): s.d=X.XOpenDisplay(b':322'); s.r=X.XDefaultRootWindow(s.d)
    def f(s): X.XSync(s.d,0)
    def rel(s,dx,dy): T.XTestFakeRelativeMotionEvent(s.d,dx,dy,0); s.f()
    def ab(s,x,y): T.XTestFakeMotionEvent(s.d,-1,x+80,y+100,0); s.f()
    def btn(s,b,on): T.XTestFakeButtonEvent(s.d,b,on,0); s.f()
    def click(s,b=1): s.btn(b,1); time.sleep(.12); s.btn(b,0); time.sleep(.4)
    def code(s,k):
        if k in KP: return KP[k]
        k=CH.get(k,k); return X.XKeysymToKeycode(s.d,X.XStringToKeysym(k.encode()))
    def kd(s,k,on): T.XTestFakeKeyEvent(s.d,s.code(k),on,0); s.f()
    def key(s,c,wait=.25):
        p=c.split('+') if len(c)>1 and '+' in c else [c]
        for k in p: s.kd(k,1); time.sleep(.04)
        time.sleep(.06)
        for k in reversed(p): s.kd(k,0); time.sleep(.03)
        time.sleep(wait)
    def type(s,t,wait=.08):
        for c in t: s.key(('Shift_L+'+c.lower()) if c.isupper() else c,wait)
    def raw(s,w,h):
        i=X.XGetImage(s.d,s.r,80,100,w,h,0xffffffff,2); c=i.contents
        b=ctypes.string_at(c.data,c.bpl*c.h); im=Image.frombuffer('RGB',(w,h),b,'raw','BGRX',c.bpl,1).copy()
        libc.free(c.data); X.XFree(i); return im
    def grab(s,w=640,h=480):
        '''the screen as 640 x 480; the text screens are 720 x 400 and get their real 4:3 shape'''
        im=s.raw(720,480)
        if im.crop((645,0,720,400)).getbbox(): return im.crop((0,0,720,400)).resize((640,480),Image.LANCZOS)
        return im.crop((0,0,640,480))
    def pos(s,im=None):
        import numpy as np
        a=np.asarray(im or s.grab()).astype(int); r=((a[:,:,0]>250)&(a[:,:,1]<60)&(a[:,:,2]<60))|(a==105).all(2)
        c=r[:165].sum(0); q=r[:466].sum(1); return int(c.argmax()),int(q.argmax()),int(c.max()),int(q.max())
    def shot(s,n,w=640,h=480): s.grab(w,h).save(f'{W}/shots/{n}.png')
    def home(s):
        for i in range(30): s.rel(-40,-40); time.sleep(.02)
    def mv(s,dx,dy,step=8,dt=.02):
        n=max(1,(max(abs(dx),abs(dy))+step-1)//step); lx=ly=0
        for i in range(1,n+1):
            x,y=round(dx*i/n),round(dy*i/n); s.rel(x-lx,y-ly); lx,ly=x,y; time.sleep(dt)
        time.sleep(.2)
    P=None; bad=0; B=b''
    def still(s,want=None,n=3,lim=2.0):
        '''wait for the picture to settle (and the cross hairs to be at want); returns it'''
        t0=time.time(); last=None; k=0
        while True:
            im=s.grab(); b=im.tobytes()
            k=k+1 if b==last else 1; last=b
            if k>=n:
                e=time.time()-t0
                if want is None or e>.3: return im
                p=s.pos(im)
                if p[:2]==want or ((p[2]<90 or p[3]<300) and e>.18) or (k>=5 and e>.13 and b!=s.B): s.B=b; return im
            if time.time()-t0>lim: return im
            time.sleep(.012)
    def sync(s):
        t0=time.time()
        while True:
            p=s.pos(s.still())
            if (p[2]>=90 and p[3]>=300) or time.time()-t0>3: break
        s.P=p[:2]; return p
    def step(s,x,y): s.rel(x-s.P[0],2*(y-s.P[1])); s.P=(x,y)
    def go(s,x,y,step=10):
        for a in range(5):
            x0,y0=s.P; n=max(1,int(max(abs(x-x0),abs(y-y0))/step+.99))
            for i in range(1,n+1): s.step(round(x0+(x-x0)*i/n),round(y0+(y-y0)*i/n)); time.sleep(.025)
            if s.arrive(x,y): return
    def arrive(s,x,y):
        '''wait until the cross hairs are at x,y; if they stay elsewhere, take that as the position'''
        t0=time.time(); k=0; old=None
        while time.time()-t0<3:
            p=s.pos(); ok=p[2]>=90 and p[3]>=300
            if ok and p[:2]==(x,y): return True
            k=k+1 if p==old else 0; old=p
            if k>45 and time.time()-t0>(1.0 if ok else .5): break
            time.sleep(.015)
        if not ok: return True
        s.bad+=1; print('off',(x,y),p); s.P=p[:2]; return False
    M=dict(Rectangle=214,Ellipse=234,Figures=254,Arc=274,Text=294,Walls=314,Doors=334,Dimensions=354,Undo=374,Utility=394,File=414,Alter=434)
    def at(s,x,y): s.go(x,y); s.click()
    def menu(s,n): s.at(560,s.M[n] if n in s.M else n); time.sleep(.5)
if __name__=='__main__':
    g=G(); s=time.sleep; g.key('Shift_L'); g.sync(); exec(sys.argv[1])
