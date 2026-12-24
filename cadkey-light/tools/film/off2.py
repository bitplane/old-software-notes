import json,subprocess,numpy as np
J=json.load(open('rec/film1.json')); ev=np.array(sorted(e[0] for e in J['events'] if e[1] in('go','f','t'))); p=subprocess.Popen(['ffmpeg','-loglevel','error','-i','rec/film1.mkv','-vf','crop=1024:28:0:740,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE); q=None; D=[]
m=subprocess.Popen(['ffmpeg','-loglevel','error','-i','rec/film1.mkv','-vf','crop=120:740:0:0,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE); q2=None
while len(b:=p.stdout.read(1024*28))==1024*28:
    c=m.stdout.read(120*740); D.append((0 if q is None else (np.abs(np.frombuffer(b,np.uint8).astype(int)-np.frombuffer(q,np.uint8))>60).sum()>8) or (q2 is not None and (np.abs(np.frombuffer(c,np.uint8).astype(int)-np.frombuffer(q2,np.uint8))>60).sum()>300)); q=b; q2=c
D=np.array(D,bool); np.save('work_D.npy',D); print(len(D),len(D)/30)
on=np.flatnonzero(D)/30
for t0 in range(0,490,40):
    E=ev[(ev>=t0)&(ev<t0+40)]; best=[]
    for lag in np.arange(-3,4,.033):
        s=0
        for e in E:
            # still just before, changing just after
            a=int((e+lag)*30); s+=D[max(0,a):a+3].any() and not D[max(0,a-3):max(0,a)].any()
        best.append((int(s),round(lag,2)))
    print(t0,len(E),sorted(best,reverse=True)[:5])
