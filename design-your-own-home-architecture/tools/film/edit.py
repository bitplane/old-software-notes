# cuts the film (on the host): edit.py prep | seg N | join
# pictures from p1..p4.avi (60 a second, every 2nd frame used), times from the .log marks, voice from v*.wav
import sys,json,subprocess,os,zlib,numpy as np
from PIL import Image,ImageDraw
D=os.path.expanduser('~/work/design-your-own-home-architecture/film/')
FPS=30; N=4; T=json.load(open(D+'len.json')); W,HA,H=704,228,231; BG=(22,24,28)
FULL=(352,266,816); MENU=FULL                  # x, y (screenshot pixels, 704x528), width
V=(350,251,600); DR=(350,256,470)
# line: [(seconds of take after the line's mark, view)] used while no menu, box or sheet is open
CAM={'03':[(0,FULL),(4.5,V)],'04':[(0,FULL)],'05':[(0,FULL)],'06':[(0,V)],'07':[(0,V)],'08':[(0,V)],
 '09':[(0,V)],'10':[(0,V)],'11':[(0,V)],'12':[(0,V)],'13':[(0,FULL),(5.5,V)],'14':[(0,V)],'15':[(0,(380,236,520))],
 '16':[(0,(380,246,520))],'17':[(0,FULL)],'18':[(0,(320,292,560))],'19':[(0,(330,281,580)),(2.6,(265,291,400))],
 '20':[(0,(290,291,430))],'21':[(0,(270,271,450))],'22':[(0,(360,278,640))],'23':[(0,(345,264,640))],
 '24':[(0,FULL),(2,DR)],'25':[(0,DR)],'26':[(0,FULL)],'27':[(0,FULL)],'28':[(0,FULL)],'29':[(0,V),(1.5,(352,257,460))]}
EXTRA={'12':(9,'12b'),'13':(13,'13b'),'22':(9,'22b'),'23':(11,'23b'),'27':(3.5,'27x')}   # line: (seconds after its mark, second line)
def moving(p):
    "for every source frame: is the pointer on the move (from the logged positions)"
    xy=[tuple(l.split()[1:3]) for l in open(D+p+'.log') if not l.startswith('MARK')]
    return [any(xy[j]!=xy[i] for j in range(max(0,i-6),min(len(xy),i+7))) for i in range(len(xy))]
def logs(p):
    m=[];n=0
    for l in open(D+p+'.log'):
        if l.startswith('MARK'): _,f,k=l.split(); m.append((k,int(f)))
        else: n+=1
    return m,n
def scan(p):
    "for every 2nd frame: a hash, and whether a menu title is lit (a menu, box or sheet is open)"
    c=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-i',D+p+'.avi','-vf',"select='not(mod(n\\,2))'",'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=10**7)
    hs=[];mn=[]
    while True:
        d=c.stdout.read(W*HA*3)
        if len(d)<W*HA*3: break
        a=np.frombuffer(d,np.uint8).reshape(HA,W,3); hs.append(zlib.crc32(d))
        dark=a[17,60:670].sum(1,dtype=int)<120
        run=best=0
        for v in dark:
            run=run+1 if v else 0; best=max(best,run)
        # the title must be lit and the bar beside it still there (not a black screen)
        mn.append(bool(best>=30 and best<300))
    json.dump([hs,mn],open(D+p+'.scan','w')); print(p,len(hs))
def plan():
    fr=[];cues=[];views=[]
    def add(src,view): fr.append(src); views.append(view)
    final=('p4',(logs('p4')[1]//2-1)*2)
    def still(src,sec,a,b):
        n=int(sec*FPS)
        for i in range(n):
            u=i/max(1,n-1); add(src,('cut',tuple(np.array(a)+(np.array(b)-np.array(a))*u)))
    cues.append(('01',.4)); still(final,.4+T['01']+.5,(352,258,490),(352,257,440))
    cues.append(('02',len(fr)/FPS+.2)); still(('title',0),.2+T['02']+.5,(352,266,800),(360,280,700))
    for p in ('p1','p2','p3','p3b','p4'):
        m,n=logs(p); hs,mn=json.load(open(D+p+'.scan'))
        if p=='p4': still(('title',0),1.6,(352,266,780),(352,266,740))
        still_n=0;j=0;talk=0;line=None;mark=0;extra=None;acc=0;mv=moving(p)
        first=m[0][1]; end=min(n-2,len(hs)*2)
        for f in range(first,end,2):
            while j<len(m) and f>=m[j][1]:
                if m[j][0] in T:
                    line=m[j][0]; mark=m[j][1]; t=max(len(fr)/FPS+.15,talk-.0); cues.append((line,t)); talk=t+T[line]+.3; still_n=0; extra=EXTRA.get(line)
                j+=1
            i=f//2
            still_n=still_n+1 if i>0 and hs[i]==hs[i-1] else 0
            if extra and (f-mark)/60>=extra[0] and len(fr)/FPS>talk+.2:
                t=len(fr)/FPS; cues.append((extra[1],t)); talk=t+T[extra[1]]+.3; extra=None
            if len(fr)/FPS>talk:                               # nobody talks: hurry along
                if still_n>12: continue                        # nothing moves at all
                acc+=1/(1.5 if mv[min(f,len(mv)-1)] else 4)    # pointer moving, or only the machine redrawing
                if acc<1: continue
                acc-=1
            v=FULL
            if line:
                for dt,c in CAM[line]:
                    if (f-mark)/60>=dt: v=c
            if mn[i]: v=MENU
            if p=='p3b': v=FULL
            add((p,f),('ease',v))
    # hold the finished drawing until the last line is said; go in close on the washroom for the door and the stool
    t29=dict(cues)['29']; A,B=int((t29+6.1)*FPS),int((t29+10.6)*FPS)
    CLOSE=(437,222,280); WHOLE=(352,257,450)
    for i in range(int(max(2.2,t29+T['29']+2.4-len(fr)/FPS)*FPS)): add(fr[-1],('ease',WHOLE))
    for i in range(A,len(views)):
        if i<B: views[i]=('ease',CLOSE)
        elif i<B+36: views[i]=('ease',WHOLE)
        else:
            u=(i-B-36)/max(1,len(views)-B-37); views[i]=('cut',(352,257,450-22*u))
    # the camera: eases to each new view over 0.8 s
    cams=[];cur=np.array((352,258,490),float);frm=cur;to=cur;k=0
    for kind,v in views:
        v=np.array(v,float)
        if kind=='cut': cur=frm=to=v;k=0
        else:
            if not np.allclose(v,to): frm=cur;to=v;k=0
            k+=1;u=min(1,k/24);u=u*u*(3-2*u);cur=frm+(to-frm)*u
        cams.append(cur*(1,1,1+.014*np.sin(len(cams)/FPS*2*np.pi/11)))   # a slow breath, so it is never a dead picture
    return fr,cues,cams
def reader(p,start):
    return subprocess.Popen(['ffmpeg','-v','error','-threads','1','-ss',f'{max(0,start-.5)/60:.4f}','-i',D+p+'.avi','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=10**7)
def title():
    im=Image.open(D+'../shots/title2.png').convert('RGB')
    ImageDraw.Draw(im).rectangle((32,16,58,31),fill=im.getpixel((100,20)))   # the busy pointer
    return np.array(im)[:HA]
def seg(k):
    fr,cues,cams=plan(); a,b=len(fr)*k//N,len(fr)*(k+1)//N
    out=subprocess.Popen(['nice','-n','10','ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-threads','1','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',D+f'seg{k}.mp4'],stdin=subprocess.PIPE)
    r=None;rp=None;rn=0;img=None;last=None;buf=None;ck=None
    sy=9/2.276; oy=(60+16-38/2.276)*9
    for i in range(a,b):
        p,f=fr[i]
        if (p,f)!=last:
            if p=='title': d=title()
            else:
                if p!=rp or f<rn or f>rn+600:
                    if r: r.kill()
                    r=reader(p,f); rp=p; rn=f
                raw=None
                while rn<=f: raw=r.stdout.read(W*HA*3); rn+=1
                d=np.frombuffer(raw,np.uint8).reshape(HA,W,3) if raw and len(raw)==W*HA*3 else None
            if d is not None:
                im=np.zeros((H,W,3),np.uint8); im[:]=BG; im[16:216,32:672]=d[16:216,32:672]
                big=np.full((H+120,W+240,3),BG,np.uint8); big[60:60+H,120:120+W]=im
                img=Image.fromarray(big).resize(((W+240)*4,(H+120)*9),Image.NEAREST); buf=None
            last=(p,f)
        key=tuple(np.round(cams[i],1))
        if buf is None or key!=ck:
            cx,cy,cw=cams[i]; ch=cw*9/16
            box=((120+cx-cw/2)*4, oy+(cy-ch/2)*sy, (120+cx+cw/2)*4, oy+(cy+ch/2)*sy)
            buf=img.resize((1920,1080),Image.BILINEAR,box=box).tobytes(); ck=key
        out.stdin.write(buf)
    out.stdin.close(); out.wait()
    if r: r.kill()
def join():
    fr,cues,_=plan(); n=len(fr)/FPS
    open(D+'segs.txt','w').write(''.join(f"file 'seg{k}.mp4'\n" for k in range(N)))
    inp=[];fl=[]
    for j,(k,t) in enumerate(cues): inp+=['-i',D+f'v{k}.wav']; fl.append(f'[{j+1}]aresample=48000,adelay={int(t*1000)}[a{j}]')
    g=';'.join(fl)+';'+''.join(f'[a{j}]' for j in range(len(cues)))+f'amix={len(cues)}:normalize=0,apad=whole_dur={n},atrim=0:{n},loudnorm=I=-15.9:TP=-2.5:LRA=7,aresample=48000[a]'
    subprocess.run(['nice','-n','10','ffmpeg','-v','error','-y','-f','concat','-i',D+'segs.txt']+inp+['-filter_complex',g,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k','-t',f'{n:.3f}','-movflags','+faststart',D+'film.mp4'],check=True)
    open(D+'timeline.tsv','w').write(''.join(f'{t:.2f}\t{k}\n' for k,t in cues)); print('film',n)
if __name__=='__main__':
    a=sys.argv[1]
    if a=='scan': scan(sys.argv[2])
    if a=='prep': f,c,k=plan(); print(len(f)/FPS); print(' '.join(f'{x}:{t:.1f}' for x,t in c))
    if a=='seg': seg(int(sys.argv[2]))
    if a=='join': join()
