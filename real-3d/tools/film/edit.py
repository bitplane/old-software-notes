# edit.py : cut the take to the narration, with zooms. A segment lasts as long as its work or its words, whichever is longer;
# spare time goes into the rests between the clicks, so the drawing keeps pace with the voice.
import json, os, subprocess, sys, wave
from multiprocessing import Pool
import numpy as np
from PIL import Image
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,B); from lines import LINES
FPS=30; ev=json.load(open(B+"/amiga/takes/take.json")); ln=json.load(open(B+"/voice/len.json"))
# views in take pixels: centre x, centre y, width (16:9). The whole Amiga screen is 922 x 720 at 50,24
W=(511,384,1280); FR=(300,226,640); FT=(500,226,900); MENU=(330,226,660); LIST=(680,560,560); SIDE=(720,226,640); TOPV=(300,560,640); BL=(420,540,760); REN=(511,384,1000); PIC=(511,400,1130)
Z={0:(300,190,620),1:W,2:LIST,3:MENU,4:W,5:W,6:SIDE,7:W,8:W,9:W,10:FR,11:W,12:MENU,13:W,14:SIDE,15:FR,16:FR,17:W,18:LIST,19:W,20:SIDE,21:MENU,22:(690,560,600),23:W,24:W,25:SIDE,26:W,27:W,28:W,29:SIDE,33:W,30:W,31:W,32:PIC}
segs=[]; 
for k,n,v in ev[next(i for i,e in enumerate(ev) if e[0]=="seg"):]:
    if k=="seg": segs.append([v,[]])
    else: segs[-1][1].append((k,n,v))
tl=[]; cues=[]                                      # tl: (source frame, view) for each picture
last=ev[-1][1]
def say(key): cues.append((len(tl)/FPS+.35,key))
def rest(n,src,z): tl.extend([(src,z)]*n)
for key,z0,z1 in (("C1",1130,1000),("C2",1000,900)):   # the finished picture first, slowly closer
    say(key); n=int((ln[key]+.75)*FPS)
    for i in range(n): tl.append((last,(520,400+(1130-(z0+(z1-z0)*i/n))*.04,z0+(z1-z0)*i/n)))
log=[]
for key,es in segs:
    say(key); need=int((ln[str(key)]+.65)*FPS); hold=[v for k,n,v in es if k=="h"]; base=5
    work=sum(1 for k,_,_ in es if k=="f")+base*len(hold); spare=max(0,need-work); tot=sum(hold) or 1; acc=0; s0=len(tl)
    for k,n,v in es:
        if k=="f": tl.append((n,Z[key]))
        else:
            acc+=spare*v/tot; m=int(acc); acc-=m; rest(base+m,n,Z[key])
    log.append((key,round((len(tl)-s0)/FPS,1),round(ln[str(key)],1)))
for key,w0,w1 in (("Z1",1130,960),("Z2",960,960),("Z3",960,1040)):
    say(key); n=int((ln[key]+(.8 if key!="Z3" else 2.4))*FPS)
    for i in range(n): w=w0+(w1-w0)*i/n; tl.append((last,(520,400,w)))
print(log); print("length",len(tl)/FPS)
# ease the camera towards each segment's view
cam=[]; cur=np.array(tl[0][1],float)
for i,(s,z) in enumerate(tl):
    t=np.array(z,float); cur=cur+(t-cur)*(.085 if i else 1); cam.append(tuple(cur))
def cap(t): return f"{int(t)//60:02d}:{int(t)%60:02d}"
open(B+"/narration.txt","w").write("\n\n".join(f"{cap(t)}  {LINES[k]}" for t,k in cues)+"\n")
sr=wave.open(B+"/voice/C1.wav").getframerate(); au=np.zeros(int(len(tl)/FPS*sr)+1,np.int16)
for t,k in cues:
    w=wave.open(f"{B}/voice/{k}.wav"); a=np.frombuffer(w.readframes(w.getnframes()),"<i2"); i=int(t*sr); a=a[:len(au)-i]; assert not au[i:i+len(a)].any(),k; au[i:i+len(a)]=a
with wave.open(B+"/voice/all.wav","wb") as w: w.setparams((1,2,sr,len(au),"NONE","")); w.writeframes(au.tobytes())
N=768*1024*3
def part(a):
    j,lo,hi=a; first=min(s for s,_ in tl[lo:hi]); 
    need=sorted({s for s,_ in tl[lo:hi]}); out=f"{B}/cut/{j}.mp4"
    enc=subprocess.Popen(["nice","-n","10","ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1920x1080","-r","30","-i","-","-c:v","libx264","-preset","fast","-crf","16","-pix_fmt","yuv420p","-colorspace","bt709","-threads","1",out],stdin=subprocess.PIPE)
    dec=None; at=-1; im=None; prev=None; buf=None
    for i in range(lo,hi):
        s=tl[i][0]
        if s!=at:
            if dec is None or s<at or s>at+400:
                if dec: dec.kill()
                dec=subprocess.Popen(["ffmpeg","-v","error","-ss",f"{max(0,s-.5)/FPS:.5f}","-threads","1","-i",B+"/amiga/takes/take.mkv","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE); at=s-1
            while at<s: d=dec.stdout.read(N); at+=1
            im=Image.frombytes("RGB",(1024,768),d); src=Image.new("RGB",(1424,900),(0,0,0)); src.paste(im,(200,66)); big=None
        x,y,w=cam[i]; h=w*9/16
        # keep the view over the screen when it is narrower than the screen
        x+=200; y+=66; y=min(max(y,h/2),900-h/2); x=min(max(x,w/2),1424-w/2)
        k=(s,round(x,1),round(y,1),round(w,1))
        if k!=prev: 
            if big is None: big=src.resize((2848,1800),0)          # doubled first: square, crisp Amiga pixels
            buf=big.resize((1920,1080),Image.BICUBIC,box=(2*(x-w/2),2*(y-h/2),2*(x+w/2),2*(y+h/2))).tobytes(); prev=k
        enc.stdin.write(buf)
    enc.stdin.close(); enc.wait(); dec and dec.kill()
if __name__=="__main__" and "plan" not in sys.argv:
    os.makedirs(B+"/cut",exist_ok=True); n=len(tl); P=12; ed=[n*i//P for i in range(P+1)]
    with Pool(4) as p: p.map(part,[(i,ed[i],ed[i+1]) for i in range(P)],chunksize=1)
    open(B+"/cut/list.txt","w").write("".join(f"file '{i}.mp4'\n" for i in range(P)))
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",B+"/cut/list.txt","-i",B+"/voice/all.wav","-map","0:v","-map","1:a","-c:v","copy","-af","loudnorm=I=-16.5:TP=-2:LRA=6,apad","-ar","48000","-c:a","aac","-b:a","160k","-t",f"{n/FPS:.4f}","-movflags","+faststart","-metadata","title=A wooden toy engine in Real 3D 1.3 demo (Amiga, 1990)",B+"/real-3d.mp4"],check=True)
