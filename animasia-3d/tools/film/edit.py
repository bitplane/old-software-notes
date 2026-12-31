# cuts the film (on the host): edit.py prep | seg N | join
# pictures from p1..p4.avi (60 a second, every 2nd frame used), times from the .log marks, voice from v*.wav
import sys,json,subprocess,os,zlib,numpy as np
from PIL import Image,ImageDraw
D=os.path.expanduser('~/work/animasia-3d/film/')
FPS=30; N=4; T=json.load(open(D+'len.json')); W,HA,H=704,228,231; BG=(0,0,0)
def V(x,y,w): return (x,(y-16)*2.276+38,w)            # x, y in snapshot pixels, width in 704-wide pixels
FULL=V(352,116,816); CV=V(352,124,660); PROF=V(372,122,470); PLAY=V(353,128,650); DLG=V(352,112,600)
# line: [(seconds of take after the line's mark, view)]
CAM={'04':[(0,FULL)],'05':[(0,PROF)],'06':[(0,CV),(2.2,PROF)],'07':[(0,FULL),(3.8,PROF)],'08':[(0,FULL),(3,CV)],
 '09':[(0,FULL),(1.5,CV),(6,FULL),(9,CV)],'10':[(0,CV)],'11':[(0,FULL),(8,CV)],'12':[(0,FULL),(3.5,CV)],
 '13':[(0,FULL),(8,CV)],'14':[(0,FULL),(11,CV)],'15':[(0,FULL),(11,CV)],'16':[(0,FULL),(2.5,V(352,118,680))],
 '17':[(0,FULL),(5,V(352,140,760))],'18':[(0,FULL),(5,CV)],'19':[(0,FULL),(4,V(352,120,730))],
 '20':[(0,DLG)],'21':[(0,PLAY)],'22':[(0,FULL)],'23':[(0,PLAY)],'24':[(0,PLAY)],
 '25':[(0,FULL),(5,DLG),(14,FULL)],'26':[(0,FULL)],'27':[(0,FULL)],'28':[(0,FULL),(1.5,DLG),(9,FULL)],
 '29':[(0,FULL),(1,DLG),(5,FULL)],'30':[(0,PLAY)]}
def logs(p):
    m=[];pos=[]
    for l in open(D+p+'.log'):
        if l.startswith('MARK'): _,f,k=l.split(); m.append((k,int(f)))
        else: pos.append(tuple(l.split()[1:3]))
    return m,pos
def scan(p):
    c=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-i',D+p+'.avi','-vf',"select='not(mod(n\\,2))'",'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=10**7)
    hs=[];full=[]
    while True:
        d=c.stdout.read(W*HA*3)
        if len(d)<W*HA*3: break
        a=np.frombuffer(d,np.uint8).reshape(HA,W,3); hs.append(zlib.crc32(d))
        full.append(bool(a[20:26,60:600].max()<40))          # no menu bar: the animation is playing full screen
    json.dump([hs,full],open(D+p+'.scan','w')); print(p,len(hs),sum(full))
def loop():
    "one full swing of the playing animation, as (take, frame) pairs, from line 23"
    hs,full=json.load(open(D+'p2.scan')); m=dict(logs('p2')[0])
    a=full.index(True)+200; seq=hs[a:a+299]
    for per in range(40,150):
        if sum(seq[i]==seq[i+per] for i in range(150))>=148: break
    else: raise SystemExit('no period found')
    print('one swing there and back takes %.3f s'%(per/30),file=sys.stderr)
    return [('p2',(a+i)*2) for i in range(per)]
def plan():
    fr=[];cues=[];views=[]
    def add(src,view): fr.append(src); views.append(view)
    lp=loop()
    def swing(sec,a,b):
        n=int(sec*FPS); s=len(fr)
        for i in range(n):
            u=i/max(1,n-1); add(lp[(s+i)%len(lp)],('cut',tuple(np.array(a)+(np.array(b)-np.array(a))*u)))
    cues.append(('01',.5)); swing(.5+T['01']+.6,PLAY,V(353,128,610))
    t=len(fr)/FPS; cues.append(('02',t+.1)); n=int((T['02']+.6)*FPS)
    for i in range(n): add(('still','splash2'),('cut',(352,266,816-150*i/n)))
    t=len(fr)/FPS; cues.append(('03',t+.2)); swing(T['03']+.9,V(353,128,700),V(353,128,610))
    for p in ('p1','p2','p3','p4'):
        m,pos=logs(p); hs,full=json.load(open(D+p+'.scan'))
        mv=[any(pos[j]!=pos[i] for j in range(max(0,i-6),min(len(pos),i+7))) for i in range(len(pos))]
        still=0;j=0;talk=len(fr)/FPS;line=None;mark=0;acc=0;skip=False
        def play(sec):                                       # the program's own playback, repeated at its own speed
            s0=len(fr)
            for q in range(int(sec*FPS)): add(lp[(len(fr))%len(lp)],('ease',PLAY))
        for f in range(m[0][1],min(len(pos)-2,len(hs)*2),2):
            while j<len(m) and f>=m[j][1]:
                line=m[j][0]; mark=m[j][1]; t=max(len(fr)/FPS+.15,talk); cues.append((line,t)); talk=t+T[line]+.3; still=0; j+=1
            if p=='p2' and line in ('23','24'):              # the loading pause after Play is left out
                if line=='23' and not skip:
                    play(talk-len(fr)/FPS); t=talk; cues.append(('24',t)); talk=t+T['24']+.3; play(talk-len(fr)/FPS+.3); skip=True
                    while j<len(m) and m[j][0]=='24': j+=1
                continue
            i=f//2
            if p=='p4' and line=='29' and full[i]:
                play(max(1.5,talk-len(fr)/FPS)); cues.append(('30',talk)); talk+=T['30']+.3; play(talk-len(fr)/FPS+.3); break
            still=still+1 if i>0 and hs[i]==hs[i-1] else 0
            playing=False
            if len(fr)/FPS>talk and not playing:                 # nobody talks: hurry along
                if still>9: continue
                acc+=1/(1.5 if mv[min(f,len(mv)-1)] else (12 if line=='17' else 5))
                if acc<1: continue
                acc-=1
            if line=='17' and len(fr)/FPS>talk+1.2 and '31' not in dict(cues):
                t=len(fr)/FPS; cues.append(('31',t)); talk=t+T['31']+.3
            v=FULL
            for dt,c in CAM[line]:
                if (f-mark)/60>=dt: v=c
            if line=='21' and not full[i]: v=FULL
            add((p,f),('ease',v))
        while len(fr)/FPS<talk: add(fr[-1],views[-1])
    # end on the finished swing, large
    t=len(fr)/FPS; swing(3.4,PLAY,V(353,128,610))
    cams=[];cur=np.array(views[0][1],float);frm=cur;to=cur;k=0
    for kind,v in views:
        v=np.array(v,float)
        if kind=='cut': cur=frm=to=v;k=0
        else:
            if not np.allclose(v,to): frm=cur;to=v;k=0
            k+=1;u=min(1,k/24);u=u*u*(3-2*u);cur=frm+(to-frm)*u
        cams.append(cur*(1,1,1+.012*np.sin(len(cams)/FPS*2*np.pi/11)))
    return fr,cues,cams
def reader(p,start):
    return subprocess.Popen(['ffmpeg','-v','error','-threads','1','-ss',f'{max(0,start-.5)/60:.4f}','-i',D+p+'.avi','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=10**7)
def seg(k):
    fr,cues,cams=plan(); a,b=len(fr)*k//N,len(fr)*(k+1)//N
    out=subprocess.Popen(['nice','-n','10','ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-threads','1','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',D+f'seg{k}.mp4'],stdin=subprocess.PIPE)
    rd={};img=None;last=None;buf=None;ck=None;cache={}
    sy=9/2.276; oy=(60+16-38/2.276)*9
    def get(p,f):
        if p=='still': return np.array(Image.open(D+'../shots/'+f+'.png').convert('RGB'))[:HA]
        if (p,f) in cache: return cache[(p,f)]
        r=rd.get(p)
        if r is None or f<r[1] or f>r[1]+600:
            if r: r[0].kill()
            r=rd[p]=[reader(p,f),f]
        raw=None
        while r[1]<=f: raw=r[0].stdout.read(W*HA*3); r[1]+=1
        return np.frombuffer(raw,np.uint8).reshape(HA,W,3) if raw and len(raw)==W*HA*3 else None
    for src in loop(): cache[src]=get(*src)
    for i in range(a,b):
        p,f=fr[i]
        if (p,f)!=last:
            d=get(p,f)
            if d is not None:
                im=np.zeros((H,W,3),np.uint8); im[16:216,32:672]=d[16:216,32:672]
                big=np.full((H+120,W+240,3),BG,np.uint8); big[60:60+H,120:120+W]=im
                img=Image.fromarray(big).resize(((W+240)*4,(H+120)*9),Image.NEAREST); buf=None
            last=(p,f)
        key=tuple(np.round(cams[i],1))
        if buf is None or key!=ck:
            cx,cy,cw=cams[i]; ch=cw*9/16
            box=((120+cx-cw/2)*4, oy+(cy-ch/2)*sy, (120+cx+cw/2)*4, oy+(cy+ch/2)*sy)
            buf=img.resize((1920,1080),Image.BOX,box=box).tobytes(); ck=key
        out.stdin.write(buf)
    out.stdin.close(); out.wait()
    for r in rd.values(): r[0].kill()
def join():
    fr,cues,_=plan(); n=len(fr)/FPS
    open(D+'segs.txt','w').write(''.join(f"file 'seg{k}.mp4'\n" for k in range(N)))
    inp=[];fl=[]
    for j,(k,t) in enumerate(cues): inp+=['-i',D+f'v{k}.wav']; fl.append(f'[{j+1}]aresample=48000,adelay={int(t*1000)}[a{j}]')
    g=';'.join(fl)+';'+''.join(f'[a{j}]' for j in range(len(cues)))+f'amix={len(cues)}:normalize=0,apad=whole_dur={n},atrim=0:{n},loudnorm=I=-15.9:TP=-2.5:LRA=7,aresample=48000[a]'
    subprocess.run(['nice','-n','10','ffmpeg','-v','error','-y','-f','concat','-i',D+'segs.txt']+inp+['-filter_complex',g,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k','-t',f'{n:.3f}','-movflags','+faststart',D+'film.mp4'],check=True)
    open(D+'timeline.tsv','w').write(''.join(f'{t:.2f}\t{k}\n' for k,t in cues)); print('film %.1f'%n)
if __name__=='__main__':
    a=sys.argv[1]
    if a=='scan': scan(sys.argv[2])
    if a=='prep': f,c,k=plan(); print(len(f)/FPS); print(' '.join(f'{x}:{t:.1f}' for x,t in c))
    if a=='seg': seg(int(sys.argv[2]))
    if a=='join': join()
