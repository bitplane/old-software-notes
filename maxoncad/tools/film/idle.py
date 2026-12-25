"""idle.py - on the emulator machine: finds the stretches in each recording when nothing moves (a lit object that only changes its colour doesn't count), as rec/idle.json"""
import glob,json,os,subprocess,sys
import numpy as np
O=json.load(open('rec/idle.json')) if sys.argv[1:] else {}
for f in [f'rec/{k}.mkv' for k in sys.argv[1:]] or sorted(glob.glob('rec/*.mkv')):       # with names: only those, the rest stays
    k=os.path.basename(f)[:-4]; p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',f,'-vf','fps=30,scale=640:512:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=1<<22); old=None; n=0; still=[]
    while len(b:=p.stdout.read(983040))==983040:
        a=np.frombuffer(b,np.uint8).reshape(512,640,3)
        if old is None: move=True
        else:
            d=np.abs(a.astype(np.int16)-old).max(axis=2)>24; ys,xs=np.nonzero(d)
            # a lit object changes on thin pale lines: pale before and pale after. Everything else is movement
            pale=(old.min(axis=2)>=96)|(old.max(axis=2)>=230)
            pa=(a.min(axis=2)>=96)|(a.max(axis=2)>=230)
            move=(d&~(pale&pa)).sum()>0
        still.append(not move); old=a.astype(np.int16); n+=1
    r=[]; i=0
    while i<n:
        j=i
        while j<n and still[j]: j+=1
        if j-i>12: r.append((round(i/30,3),round(j/30,3)))
        i=max(j,i+1)
    O[k]=r; print(k,round(n/30,1),'still',round(sum(b-a for a,b in r),1),[(a,b) for a,b in r][:12])
json.dump(O,open('rec/idle.json','w'))
