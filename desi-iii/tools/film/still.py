"""still.py SCENE... - on EMU_HOST: for each frame of rec/SCENE.mkv, how many pixels changed since the one before; written to rec/SCENE.npy"""
import subprocess,sys,os
import numpy as np
R=os.path.expanduser('~/desi-film/')
for sc in sys.argv[1:]:
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',f'{R}rec/{sc}.mkv','-vf','fps=30','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE,bufsize=1<<22); l=None; o=[]
    while len(b:=p.stdout.read(1024*768))==1024*768:
        a=np.frombuffer(b,np.uint8); o.append(0 if l is None or b==l[1] else int((np.abs(a.astype(np.int16)-l[0])>12).sum())); l=(a.astype(np.int16) if l is None or b!=l[1] else l[0],b)
    np.save(f'{R}rec/{sc}.npy',np.array(o)); print(sc,len(o),'frames, moving',sum(x>0 for x in o))
