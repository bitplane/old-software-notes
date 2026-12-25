"""recorder.py NAME - films the Acorn's screen (without the emulator's menu bar) on display :591 at 30 pictures a second, lossless, into ~/tmp/3d-editor-film/rec/NAME.mkv until rec/stop is there. rec/NAME.t0 holds the time of the first picture"""
import os,sys,time,subprocess,ctypes
import numpy as np
W,H=1024,768; P=ctypes.c_void_p; X=ctypes.CDLL('libX11.so.6')
class XImage(ctypes.Structure): _fields_=[(n,ctypes.c_int) for n in('width','height','xoffset','format')]+[('data',ctypes.POINTER(ctypes.c_char))]+[(n,ctypes.c_int) for n in('byte_order','bitmap_unit','bitmap_bit_order','bitmap_pad','depth','bytes_per_line','bits_per_pixel')]
X.XOpenDisplay.restype=P; X.XDefaultRootWindow.restype=ctypes.c_ulong; X.XDefaultRootWindow.argtypes=[P]
X.XGetImage.restype=ctypes.POINTER(XImage); X.XGetImage.argtypes=[P,ctypes.c_ulong,ctypes.c_int,ctypes.c_int,ctypes.c_uint,ctypes.c_uint,ctypes.c_ulong,ctypes.c_int]; X.XDestroyImage.argtypes=[ctypes.POINTER(XImage)]
R=os.path.expanduser('~/tmp/3d-editor-film/rec'); os.makedirs(R,exist_ok=True); n=sys.argv[1]; d=X.XOpenDisplay(b':591'); root=X.XDefaultRootWindow(d); LIMIT=1500
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264rgb','-preset','ultrafast','-qp','0','-g','150','-threads','4',f'{R}/{n}.mkv'],stdin=subprocess.PIPE)
def look():
    i=X.XGetImage(d,root,0,22,W,H,0xffffffff,2); c=i.contents; a=np.frombuffer(ctypes.string_at(c.data,c.bytes_per_line*c.height),np.uint8).reshape(c.height,-1,4)[:,:,2::-1].tobytes(); X.XDestroyImage(i); return a
t0=time.time(); open(f'{R}/{n}.t0','w').write(repr(t0)); k=late=0
while not os.path.exists(R+'/stop') and time.time()-t0<LIMIT:
    a=look(); now=int((time.time()-t0)*30)
    while k<=now: p.stdin.write(a); k+=1; late+=1
    late-=1; time.sleep(max(0,t0+k/30-time.time()))
p.stdin.close(); p.wait(); print('recorded',n,k,'pictures, repeated',late)
