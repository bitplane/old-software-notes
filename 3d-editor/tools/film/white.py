"""white.py FILM - full-screen brightness jumps: lists every change of the mean by more than 60, and any bright stretch shorter than a second between two dark ones"""
import subprocess,sys
import numpy as np
p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-vf','scale=64:36:flags=area,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE); M=[]
while len(q:=p.stdout.read(2304))==2304: M.append(np.frombuffer(q,np.uint8).mean())
M=np.array(M); j=[i for i in range(1,len(M)) if abs(M[i]-M[i-1])>60]; print(len(M),'pictures, jumps at',[(round(i/30,2),int(M[i-1]),int(M[i])) for i in j]); print('closest two',min((b-a)/30 for a,b in zip(j,j[1:])) if len(j)>1 else None)
