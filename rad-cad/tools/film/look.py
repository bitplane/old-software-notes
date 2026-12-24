"""look.py NAME X0 Y0 X1 Y1 [from to] - on EMU_HOST: when the picture in the box changes in a recording"""
import sys,subprocess,numpy as np
n,*b=sys.argv[1:]; b=list(map(float,b)); x0,y0,x1,y1=map(int,b[:4]); a,z=(b+[0,999])[4:6]
p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',f'rec/{n}.mkv','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE); k=0; last=None; out=[]
while len(q:=p.stdout.read(640*480))==640*480:
    f=np.frombuffer(q,np.uint8).reshape(480,640)[y0:y1,x0:x1]; t=k/30; k+=1
    if last is None or (f!=last).any():
        if a<=t<=z: out.append((round(t,2),int((f>100).sum())))
        last=f
print(k/30,out)
