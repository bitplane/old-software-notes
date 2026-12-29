# cuts the film: edit.py prep | seg N | join ; pictures from p0..p4.mkv, times from the .log marks, voice v*.wav
import sys,json,subprocess,re,os,numpy as np
from PIL import Image
D='~/work/dyoh-land/film/'; FPS=30; T=json.load(open(D+'len.json'))
FULL=(352,277,816)  # y's are 12 too low throughout: see DY
DY=-12
CAM={ # line: [(seconds after the line starts, centre x, centre y, width)]
'01':[(0,352,277,816),(1.2,352,250,640),(4.6,352,250,640),(5.6,230,425,400)],
'02':[(0,230,425,400),(.6,250,360,420),(5,480,360,420),(9.5,352,277,816)],
'03':[(0,)+FULL,(4.6,)+FULL,(5.4,340,235,560)],
'04':[(0,340,235,560),(3.9,340,235,560),(4.7,)+FULL],
'05':[(0,)+FULL],'06':[(0,)+FULL,(1.2,340,300,500)],
'07':[(0,340,300,500)],'08':[(0,340,300,500),(1,235,300,440)],
'09':[(0,235,300,440),(.7,280,230,540),(3,350,215,580)],
'10':[(0,350,215,580),(1.6,250,360,480),(4.2,250,360,480),(5,)+FULL],
'11':[(0,)+FULL,(.9,370,395,420)],'12':[(0,370,395,420),(.9,270,350,500),(3.4,)+FULL],
'13':[(0,)+FULL,(3,)+FULL,(4.2,350,370,460)],
'14':[(0,350,370,460),(.7,280,340,560),(3.4,)+FULL],'15':[(0,)+FULL,(1,290,300,620)],
'16':[(0,290,300,620),(2,350,215,580),(7.2,)+FULL],'17':[(0,)+FULL,(1.4,310,220,520)],
'18':[(0,310,220,520),(.8,300,290,580),(4,)+FULL],
'19':[(0,)+FULL,(1,420,190,520),(3.4,352,230,700)],'20':[(0,352,230,700),(.8,352,170,540),(2.4,)+FULL],
'21':[(0,)+FULL,(.7,420,320,460)],'22':[(0,420,320,460)],
'23':[(0,420,320,460),(.6,)+FULL,(4.5,)+FULL,(5.5,400,365,500)],'24':[(0,400,365,500)],
'25':[(0,400,365,500),(1.2,)+FULL],'26':[(0,)+FULL,(1,350,340,560)],'27':[(0,350,340,560),(.8,)+FULL],
'31':[(0,)+FULL],'32':[(0,)+FULL],'33':[(0,)+FULL,(.6,480,170,440),(2.4,480,170,440),(3.3,)+FULL],'34':[(0,)+FULL]}
def logs(p):
    m=[];n=0
    for l in open(D+p+'.log'):
        if l.startswith('MARK'): _,f,k=l.split(); m.append((k,int(f)))
        else: n+=1
    return m,n
def plan():
    fr=[];cues=[];tl=json.load(open(D+'title.json'))   # frames as (part, source frame at 60/s)
    fr+=[('p0',f) for f in range(tl['finder0'],tl['finder1'],2)]; t0=len(fr)
    n1=int((T['01']+.7+T['02']+.6)*FPS)
    fr+=[('title',0)]*n1
    cues+=[('01',t0/FPS+.4),('02',t0/FPS+.4+T['01']+.6)]
    for p in ('p1','p2','p3','p4'):
        m,n=logs(p); s=len(fr); first=m[0][1]
        end=n-(56 if p!='p4' else 4); H=json.load(open(D+p+'.hash')); still=0; j=0; talk=0
        for f in range(first,end,2):
            while j<len(m) and f>=m[j][1]: cues.append((m[j][0],len(fr)/FPS+.15)); talk=cues[-1][1]+T[m[j][0]]+.25; j+=1; still=0
            still=still+1 if f//2<len(H) and f//2>0 and H[f//2]==H[f//2-1] else 0
            if still>18 and len(fr)/FPS>talk: continue      # nothing moves and nobody talks: leave it out
            fr.append((p,f))
    fr+=[fr[-1]]*int(1.2*FPS)
    keys=[(0,)+FULL]
    for k,t in cues:
        for d,*c in CAM.get(k,[]): keys.append((t+d,*c))
    keys.sort(key=lambda k:k[0]); return fr,cues,keys
def cam(keys,t):
    # the camera moves for up to 0.9 s before each key's time + 0.9, holding in between
    cur=np.array(keys[0][1:],float); 
    for (ta,*c) in keys:
        if ta>t: break
        u=min(1,(t-ta)/(3.8 if tuple(c)==(480,360,420) else .9)); u=u*u*(3-2*u); cur=cur+(np.array(c,float)-cur)*u
    return cur
def reader(p,start):
    c=subprocess.Popen(['ffmpeg','-v','error','-i',D+p+'.avi','-vf',f"select='gte(n\\,{start})*not(mod(n-{start}\\,2))'",'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=10**7)
    return c
def seg(k,N=6):
    fr,cues,keys=plan(); a,b=len(fr)*k//N,len(fr)*(k+1)//N
    w,ha,h=704,228,231
    out=subprocess.Popen(['nice','-n','10','ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-threads','1','-c:v','libx264','-preset','superfast','-crf','17','-pix_fmt','yuv420p',D+f'seg{k}.mp4'],stdin=subprocess.PIPE)
    r=None;rp=None;rn=None;img=None;last=None;buf=None
    y0,y1=16,216; x0,x1=32,672
    for i in range(a,b):
        p,f=fr[i]
        if (p,f)!=last:
            if p=='title': d=np.array(Image.open(D+'../shots/title.png').convert('RGB'))[:ha].tobytes()
            else:
                if p!=rp or f<rn:
                    if r: r.kill()
                    r=reader(p,f); rp=p; rn=f
                d=None
                while rn<=f: d=r.stdout.read(w*ha*3); rn+=2
            if d and len(d)==w*ha*3:
                im=np.zeros((h,w,3),np.uint8); im[:ha]=np.frombuffer(d,np.uint8).reshape(ha,w,3); im[:y0]=im[y1:]=(22,24,28); im[:,:x0]=im[:,x1:]=(22,24,28)
                big=np.full((h+120,w+240,3),(22,24,28),np.uint8); big[60:60+h,120:120+w]=im
                img=Image.fromarray(big).resize(((w+240)*4,(h+120)*9),0); buf=None
            last=(p,f)
        c=cam(keys,i/FPS); key=tuple(np.round(c,2))
        if buf is None or key!=ck:
            cx,cy,cw=c; cy+=DY; ch=cw*9/16; sx=4; sy=9*h/528; ox=120*4; oy=60*9
            box=(ox+(cx-cw/2)*sx,oy+(cy-ch/2)*sy,ox+(cx+cw/2)*sx,oy+(cy+ch/2)*sy)
            buf=img.resize((1920,1080),Image.BILINEAR,box=box).tobytes(); ck=key
        out.stdin.write(buf)
    out.stdin.close(); out.wait()
def join():
    fr,cues,_=plan(); n=len(fr)/FPS
    open(D+'segs.txt','w').write(''.join(f"file 'seg{k}.mp4'\n" for k in range(6)))
    inp=[];fl=[]
    for j,(k,t) in enumerate(cues): inp+=['-i',D+f'v{k}.wav']; fl.append(f'[{j+1}]aresample=48000,adelay={int(t*1000)}[a{j}]')
    g=';'.join(fl)+';'+''.join(f'[a{j}]' for j in range(len(cues)))+f'amix={len(cues)}:normalize=0,apad=whole_dur={n},atrim=0:{n},loudnorm=I=-16.5:TP=-2:LRA=7,aresample=48000[a]'
    subprocess.run(['nice','-n','10','ffmpeg','-v','error','-y','-f','concat','-i',D+'segs.txt']+inp+['-filter_complex',g,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',D+'film.mp4'],check=True)
    open(D+'timeline.tsv','w').write(''.join(f'{t:.2f}\t{k}\n' for k,t in cues)); print('film',n)
if __name__=='__main__':
    a=sys.argv[1]
    if a=='prep': f,c,k=plan(); print(len(f)/FPS); print([(x,round(t,1)) for x,t in c])
    if a=='seg': seg(int(sys.argv[2]))
    if a=='join': join()
