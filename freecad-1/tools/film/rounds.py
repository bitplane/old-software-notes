"""rounds.py OUT MKV FROM TO N K [T:PICTURE] - on the emulator machine: one whole round of the door, every saved picture once, from a recording of several rounds.
The program keeps the time: a round of 6 seconds takes 6 seconds. But it draws only about 25 of the 30 pictures a second, and other ones in each round. So the pictures are collected from all rounds and put in order by
their time within the round. T:PICTURE says that at time T the recording shows that picture, to know where the round starts; without it, it starts after the biggest change. Only the drawing (BOX) is compared.
Writes K rounds into rec/OUT.mkv at 30 a second, and rec/OUT.json: the length of a round, and the time of a first picture."""
import sys,subprocess,json,os,hashlib
from collections import Counter,defaultdict
import numpy as np
R=os.path.expanduser('~/tmp/freecad-1-film/rec/'); out,mkv,a,b,N,K=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); W,H=1450,1000
BOX=[int(v) for v in os.environ.get('BOX','4,50,1420,520').split(',')]; part=lambda q:np.frombuffer(q,np.uint8).reshape(H,W,3)[BOX[1]:BOX[3],BOX[0]:BOX[2]]; name=lambda q:hashlib.md5(part(q).tobytes()).hexdigest()
def grab(*o): return subprocess.Popen(['ffmpeg','-loglevel','error',*map(str,o),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=1<<22)
p=grab('-ss',f'{a:.3f}','-i',R+mkv+'.mkv','-t',f'{b-a:.3f}'); runs=[]; pics={}; i=0
while len(q:=p.stdout.read(W*H*3))==W*H*3:
    h=name(q)
    if runs and runs[-1][0]==h: runs[-1][2]+=1
    else: runs.append([h,i,1])
    pics[h]=q; i+=1
C=Counter(r[0] for r in runs); S=defaultdict(list)
for h,s,n in runs: S[h].append(s/60)
P0=(N-1)*.0333; D=[y-x for v in S.values() for x,y in zip(v,v[1:]) if abs(y-x-P0)<.4]; P=float(np.median(D)); print(i,'looked at,',len(pics),'different, a round takes %.3f s'%P,'seen how often',sorted(Counter(C.values()).items()))
def phase(v): z=np.exp(2j*np.pi*np.array(v)/P).mean(); return float(np.angle(z)/(2*np.pi)*P%P),abs(z)
F={h:phase(v) for h,v in S.items()}; few=float(os.environ.get('FEW','0')); keep=[h for h in F if C[h]>few and F[h][1]>.9]; o=sorted(keep,key=lambda h:F[h][0]); print('kept',len(o))
ink={h:part(pics[h]).min(2)<128 for h in o}; dif=lambda x,y:int((ink[x]^ink[y]).sum())
for _ in range(3):                       # two pictures that were never seen in one round can have nearly the same time: then the order that changes least from picture to picture is the right one
    for k in range(1,len(o)-2):
        w,x,y,z=o[k-1:k+3]
        if abs(F[x][0]-F[y][0])<.02 and dif(w,y)+dif(x,z)<dif(w,x)+dif(y,z): o[k],o[k+1]=y,x; print('swapped at',round(F[x][0],3))
d=[int((ink[x]^ink[y]).sum()) for x,y in zip(o,o[1:]+o[:1])]
if len(sys.argv)>7:
    t,k=sys.argv[7].split(':'); q=grab('-ss',t,'-i',R+mkv+'.mkv','-frames:v','1').stdout.read(W*H*3); x=o.index(name(q)); s=(x+1 if int(k)==N else x-int(k)+1)%len(o)
else: s=(int(np.argmax(d))+1)%len(o)
o=o[s:]+o[:s]; f=[(F[h][0]-F[o[0]][0])%P for h in o]; g=[y-x for x,y in zip(f,f[1:])]; print('pictures',len(o),'of',N,'| steps in ms, least %.0f most %.0f'%(min(g)*1000,max(g)*1000),'| widest after pictures',[k+1 for k,v in enumerate(g) if v>.055])
d=d[s:]+d[:s]; print('change at the end of the round',d[-1],'others at most',max(d[:-1]))
if len(o)!=N and not os.environ.get('ANY'): sys.exit('not all there')
e=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','ultrafast','-qp','0','-pix_fmt','yuv444p','-g','10',R+out+'.mkv'],stdin=subprocess.PIPE)
for _ in range(K):
    for h in o: e.stdin.write(pics[h])
e.stdin.close(); e.wait(); json.dump(dict(n=len(o),k=K,round=P,first=a+S[o[0]][0]),open(R+out+'.json','w')); print('written',K*len(o))
