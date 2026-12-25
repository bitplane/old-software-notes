"""shimmer.py FILM - on the emulator machine: in every still stretch, how much any dot changes from frame to frame, and whether the dots are pure black and white"""
import json,subprocess,sys
import numpy as np
T=json.load(open('timeline.json'))['tl']
for k,a,b,s,e,v in T:
    if (k=='film' and b-a>.01) or e-s<1.5: continue
    p=subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{s+.5:.2f}','-t',f'{min(3,e-s-.8):.2f}','-i',sys.argv[1],'-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    f=np.frombuffer(p,np.uint8).reshape(-1,1080,1920).astype(np.int16); d=np.abs(np.diff(f,axis=0)) if len(f)>1 else np.zeros((1,1,1))
    print('%d:%04.1f'%divmod(s,60),v,len(f),'frames, largest change',d.max(),'dots changing by more than 12:',int((d>12).sum(axis=(1,2)).max()),'grays in between %.2f%%'%(100*((f[0]>40)&(f[0]<215)).mean()))
