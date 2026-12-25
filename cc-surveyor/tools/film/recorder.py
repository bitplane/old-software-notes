"""recorder.py NAME - on the other machine: films the emulator's screen at 30 pictures a second, one pixel for each dot of the program, into rec/NAME.mkv until rec/stop is there (30 minutes at the longest). rec/NAME.t0 holds the time of the first picture"""
import os,sys,time,subprocess,ctypes
import numpy as np
sys.path.insert(0,os.path.expanduser('~/tmp/cc-surveyor-film')); import hand as r
n=sys.argv[1]; d=r.dpy(); X=r.X
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x480','-r','30','-i','-','-c:v','libx264rgb','-preset','ultrafast','-qp','0','-threads','2',f'rec/{n}.mkv'],stdin=subprocess.PIPE)
def look():
    i=X.XGetImage(d,X.XDefaultRootWindow(d),0,0,1440,960,0xffffffff,2); c=i.contents; a=np.frombuffer(ctypes.string_at(c.data,c.bytes_per_line*c.height),np.uint8).reshape(c.height,-1,4)[::2,:1440:2,2::-1].tobytes(); X.XDestroyImage(i); return a
t0=time.time(); open(f'rec/{n}.t0','w').write(repr(t0)); k=late=0
while not os.path.exists('rec/stop') and time.time()-t0<1800:
    a=look(); now=int((time.time()-t0)*30)
    while k<=now: p.stdin.write(a); k+=1; late+=1
    late-=1; time.sleep(max(0,t0+k/30-time.time()))
p.stdin.close(); p.wait(); print('recorded',n,k,'pictures, repeated',late)
