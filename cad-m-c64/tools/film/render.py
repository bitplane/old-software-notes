"""python3 render.py SCENE   raw frames + cues -> 1920x1080 h264 without sound. The view glides to each new cue."""
import sys,json,struct,zlib,subprocess; import numpy as np
n=sys.argv[1]; PAL=np.array(eval(open('pal.txt').read())[:16]+[(16,18,24)],float); H,W=232,368
r,g,b=PAL.T; Y=np.clip(16+.1826*r+.6142*g+.0620*b,0,255); U=128-.1006*r-.3386*g+.4392*b; V=128+.4392*r-.3989*g-.0403*b
Y,U,V=[np.round(a).astype(np.uint8) for a in (Y,U,V)]
fr=[]; f=open('raw/%s.raw'%n,'rb')
while (h:=f.read(4)): fr.append(f.read(struct.unpack('<I',h)[0]))
HOLD=dict(c4=.6,d4=1.2,e2=1.6,e3=1.0,h2=1.0)   # a moment longer to look at what was made
cues=json.load(open('raw/%s.json'%n))
# a line whose picture runs much longer than its words is played faster, at most 1.6 times
import wave
LN={l.split('|')[0]:float(l.split('|')[2]) for l in open('script.txt') if l[0]!='#'}
def vl(i): w=wave.open('voice/%s.wav'%i); return w.getnframes()/w.getframerate()
says=[c for c in cues if c[1]=='say']; new=[]; mp={}
for i,c in enumerate(says):
    a=c[0]; z=says[i+1][0] if i+1<len(says) else len(fr); k=max(1,min(1.6,(z-a)/30/(vl(c[2])+LN[c[2]]+.9))); m=int(round((z-a)/k)); base=len(new)
    for f in range(a,z+1): mp[f]=base+int((f-a)/k)
    new+=[fr[min(z-1,a+int(j*k))] for j in range(m)]; new+=[fr[z-1]]*int(30*HOLD.get(c[2],0)); print(c[2],'x%.2f'%k,round((z-a)/30,1),'->',round(m/30,1))
fr=new
for c in cues: c[0]=mp[c[0]]
# a second sentence said over a long stretch of work: (seconds into the raw scene, line); it doesn't change the pace
for t,i in dict(e3=[(21.3,'e3b')]).get(n,[]): cues.append([mp[int(t*30)],'say',i])
json.dump(cues,open('cut/%s.json'%n,'w'))
views=[c for c in cues if c[1]=='view']
def lim(v):
    x,y,w=v; h=w*.75*9/16
    if w<=330: x=min(max(x,w/2-3),323-w/2); y=min(max(y,-3),203-h)
    elif w<494: x=160; y=min(max(y,-3 if h<206 else -(h-200)/2),203-h if h<206 else 0)
    return np.array([x,y,w],float)
cur=lim(views[0][2]) if views else lim((160,-4,494)); src=dst=cur; t0=-99; D=26
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s','1920x1080','-r','30','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','16','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-video_track_timescale','15360','cut/%s.mp4'%n],stdin=subprocess.PIPE)
last=None; out=None
for i,z in enumerate(fr):
    for c in views:
        if c[0]==i and i>0: src=cur; dst=lim(c[2]); t0=i
    k=min(max((i-t0)/D,0),1); k=k*k*(3-2*k); cur=src+(dst-src)*k
    key=(z,tuple(cur))
    if key!=last:
        im=np.frombuffer(zlib.decompress(z),np.uint8).reshape(H,W); im=np.pad(im,1,constant_values=16)
        x,y,w=cur; h=w*.75*9/16
        def idx(m,a,l,off,big):
            q=a+(np.arange(m)+.5)*l/m; j=np.floor(q).astype(int)+off+1; return j
        # a thin rim of the C64's own border stays; beyond it the picture is dark
        xi=idx(1920,x-w/2,w,24,0); yi=idx(1080,y,h,16,0)
        xi[(xi<25-5)|(xi>=25+320+5)]=0; yi[(yi<17-4)|(yi>=17+200+4)]=0
        a=im[yi][:,xi]; s=a[::2,::2]; out=Y[a].tobytes()+U[s].tobytes()+V[s].tobytes(); last=key
    p.stdin.write(out)
p.stdin.close(); print(n,len(fr),p.wait())
