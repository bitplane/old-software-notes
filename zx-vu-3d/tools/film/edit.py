"""cut the film: retime each script line's segment to the voice, zoom, show the keys, mix the voice"""
import json, wave, subprocess, sys, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W='~/work/zx-vu-3d'; FPS=30
take=json.load(open(W+'/takes/film.json')); voice=json.load(open(W+'/voice.json'))
frames=take['frames']; events=take['events']
marks=[(t,v) for t,k,v in events if k=='mark']
def lit(n):
    return int((np.asarray(Image.open('%s/takes/film/%05d.png'%(W,n)).convert('RGB'),dtype=np.int16)[54:170,46:266].sum(2)>200).sum())
def drop_blinks():
    # the program rubs the outline out and dots it in again at every slice: leave out the half-drawn pictures
    m={v:t for t,v in marks}; lo,hi=m['a13'],m['a20']
    idx=[i for i,(t,n) in enumerate(frames) if lo<=t<hi]; L={i:lit(frames[i][1]) for i in idx}
    keep=[]; prev=0
    for j,i in enumerate(idx):
        nxt=max([L[k] for k in idx[j+1:j+5] if frames[k][0]-frames[i][0]<0.6] or [0])
        if L[i]<0.97*min(prev,nxt): continue
        prev=L[i]; keep.append(i)
    gone=set(idx)-set(keep)
    return [f for i,f in enumerate(frames) if i not in gone]
frames=drop_blinks()
seg={v:(t,marks[i+1][0]) for i,(t,v) in enumerate(marks[:-1])}
def display_at():
    # Display's banner is pale on the top row; the main menu has nothing there
    a,b=seg['a22']
    for t,n in frames:
        if a<t<b and (np.asarray(Image.open('%s/takes/film/%05d.png'%(W,n)).convert('RGB'))[24:32,36:96].min(2)>150).sum()>60: return t
    return b
DISPLAY_AT=display_at()
def frame_at(t):
    lo,hi=0,len(frames)-1
    while lo<hi:
        m=(lo+hi+1)//2
        if frames[m][0]<=t: lo=m
        else: hi=m-1
    return frames[lo][1]
VIEWS=dict(full=(0,0,320), paper=(32,24,256), close=(102,79,128), fig=(118,91,96), small=(80,68,160), bell=(78,63,176))
VIEW={k:v[1] for k,v in voice.items()}
VIEW.update(a08='fig',a09='fig',a10='fig',a11='fig',a12='fig',a13='close',a14='close',a15='close',a22='small',a23='small')
# longest time one captured picture may stay when playing a segment at its natural pace
CAP=dict(a08=0.16,a09=0.16,a10=0.16,a11=0.16,a13=0.35,a14=0.35,a15=0.3,a16=0.2,a17=0.14,a18=0.16,a19=0.2,a22=0.4,a23=0.3,a24=0.3,a25=0.3)
def natural(a,b,cap,floor=1/30):
    """steps (raw_start, raw_end, shown seconds) over the raw range"""
    ts=sorted({a,b,*[t for t,_ in frames if a<t<b],*[t for t,k,_ in events if k in('down','up') and a<t<b]})
    downs={t for t,k,_ in events if k=='down'}
    out=[]
    for x,y in zip(ts,ts[1:]):
        d=min(y-x,cap)
        if x in downs: d=max(d,0.12)
        out.append([x,y,d])
    return out
def stills(a,b,T):
    # only finished pictures of the turning wire frame, evenly paced
    ts=[t for t,_ in frames if a<=t<b]
    good=[t for t,u in zip(ts,ts[1:]+[b]) if u-t>0.6]
    return [[t+0.01,t+0.01,T/len(good)] for t in good]
def fit(steps,target,stretch=1.35,over=3.0):
    n=sum(s[2] for s in steps)
    if n>target+over: k=(target+over)/n
    elif n<target: k=min(stretch,target/max(n,0.1))
    else: k=1
    for s in steps: s[2]*=k
    n*=k
    if n<target: steps.append([steps[-1][1],steps[-1][1],target-n])
    return steps
HOLD=dict(a20=[('Y',3.0)],a21=[('ENTER',0.6),('R',3.5)],a28=[('A',1.3),('L',1.0)])
def plan():
    out=[]   # (line id, view name, [steps])
    for lid,(length,view,text) in voice.items():
        a,b=seg[lid]; T=length+0.7
        cap=CAP.get(lid,0.25); over=3.0
        if lid in('a02','a03','a04'):
            # a look ahead while he says what it is for
            if lid=='a02': a,b=seg['a25']; steps=stills(a,b,T); view='paper'
            elif lid=='a03': a,b=seg['a29']; steps=fit(natural(a,b,0.12),T,over=0); view='bell'
            else: a,b=seg['a13'][0],seg['a19'][1]; steps=fit(natural(a,b,0.04),T,over=0); view='paper'
        elif lid=='a29':
            steps=fit(natural(a,b,0.2),T,over=4.0)
        elif lid=='a30':
            steps=fit(natural(a,b,0.3),T+2.5)
        else:
            if lid in('a09','a11','a10'): over=4.0
            if lid in('a17','a18','a15'): over=2.5
            if lid in('a23','a25','a26','a21'): over=4.5
            steps=fit(natural(a,b,cap),T,over=over)
        # let a question stand long enough to be read before it is answered
        for key,extra in HOLD.get(lid,()):
            t=next(t for t,k,v in events if k=='down' and v==key and a<=t<b)
            i=max(j for j,st in enumerate(steps) if st[0]<t)
            steps.insert(i+1,[t-0.001,t-0.001,extra])
        if not lid in('a02','a03','a04'): view=VIEW.get(lid,view)
        out.append((lid,view,steps))
    return out
FONT=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',58)
SMALL=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
ARROW={'5':'left','6':'down','7':'up','8':'right'}
def keycap(canvas,label,count,moving):
    d=ImageDraw.Draw(canvas)
    if label=='four':
        for i,(k,sub) in enumerate((('5','left'),('6','down'),('7','up'),('8','right'))):
            if i>count: break
            y=520+i*140
            d.rounded_rectangle((1720,y-50,1820,y+58),14,fill=(70,70,74)); d.rounded_rectangle((1720,y-58,1820,y+50),14,fill=(205,205,200))
            d.text((1770,y-4),k,font=FONT,fill=(20,20,20),anchor='mm')
            d.text((1872,y-4),sub,font=SMALL,fill=(200,200,200),anchor='mm')
        return
    shift=label.startswith('SHIFT+'); k=label.split('+')[-1]
    def cap(cx,cy,w,h,text,font):
        d.rounded_rectangle((cx-w//2,cy-h//2+8,cx+w//2,cy+h//2+8),16,fill=(70,70,74))
        d.rounded_rectangle((cx-w//2,cy-h//2,cx+w//2,cy+h//2),16,fill=(205,205,200))
        d.text((cx,cy),text,font=font,fill=(20,20,20),anchor='mm')
    cx=1800
    if shift: cap(cx,770,200,70,'CAPS SHIFT',SMALL)
    big=len(k)>2
    cap(cx,880,200 if big else 120,120,k,SMALL if big else FONT)
    sub=ARROW.get(k,'') if moving else ''
    if count>1: sub=(sub+'  ' if sub else '')+'× %d'%count
    if sub: d.text((cx,985),sub,font=SMALL,fill=(200,200,200),anchor='mm')
@functools.lru_cache(maxsize=4)
def upscaled(n):
    return Image.open('%s/takes/film/%05d.png'%(W,n)).convert('RGB').resize((2560,1920),Image.NEAREST)
def compose(n,view,key,inset):
    x,y,w=view
    pre=upscaled(n)
    canvas=Image.new('RGB',(1920,1080),(12,12,14))
    canvas.paste(pre.resize((1440,1080),Image.BOX,box=(x*8,y*8,(x+w)*8,(y+w*0.75)*8)),(240,0))
    if inset:
        s=pre.resize((1152,36),Image.BOX,box=(32*8,208*8,288*8,216*8))
        ImageDraw.Draw(canvas).rectangle((372,1012,1548,1068),fill=(200,200,200))
        canvas.paste(s,(384,1022))
    if key: keycap(canvas,*key)
    return canvas.tobytes()
def main():
    part,parts=int(sys.argv[1]),int(sys.argv[2])
    P=plan()
    total=sum(sum(s[2] for s in steps) for _,_,steps in P)
    print('length %.1f'%total,{l:round(sum(s[2] for s in st),1) for l,_,st in P})
    if '--plan' in sys.argv: return
    # picture
    enc=subprocess.Popen(['nice','-n','10','ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-',
        '-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-threads','1',W+'/build/part%d.mp4'%part],stdin=subprocess.PIPE)
    shown22=None; clock=0.0; nframe=0; cur=VIEWS['full']; starts={}; last=(None,None)
    key=None; keyt=-9; count=0; run=0; prevsame=None; longest=(0,'',0); total_n=int(round(total*FPS)); LO=total_n*part//parts; HI=total_n*(part+1)//parts if part<parts-1 else 10**9
    downs=[]; skip=0; off=False
    for t,k,v in events:
        # the emulator's own keys (tape menu, writing the tape file) were pressed with the camera off
        if k=='mark': off=False
        if k!='down': continue
        if v=='F1': skip=4
        if v=='F6': off=True
        if skip: skip-=1; continue
        if not off: downs.append((t,v))
    for lid,vname,steps in P:
        starts[lid]=clock; frm=cur; to=VIEWS[vname]; t0=clock; key=None; count=0
        preview=lid in('a02','a03','a04'); moving=lid in('a07','a08','a09','a10','a11','a23','a25')
        for a,b,d in steps:
            end=clock+d
            for t,v in downs:
                if a<=t<b and not preview:
                    if key==v and clock-keyt<2.5: count+=1
                    else: key,count=v,1
                    keyt=clock
            while nframe/FPS<end:
                now=nframe/FPS
                u=min(1,(now-t0)/0.8); u=u*u*(3-2*u)
                cur=tuple(round(f+(g-f)*u,2) for f,g in zip(frm,to))
                if lid=='a07':
                    v=max(0,min(1,(now-t0-3.0)/5.0)); v=v*v*(3-2*v)
                    if v>0: cur=tuple(round(f+(g-f)*v,2) for f,g in zip(VIEWS['paper'],VIEWS['close']))
                if lid=='a22' and a<DISPLAY_AT: cur=VIEWS['full']
                elif lid=='a22':
                    v=max(0,min(1,(now-shown22)/0.8)) if shown22 is not None else 0; v=v*v*(3-2*v); cur=tuple(round(f+(g-f)*v,2) for f,g in zip(VIEWS['full'],VIEWS['small']))
                    if shown22 is None: shown22=now
                if lid=='a30':
                    v=max(0,min(1,(now-t0-2.0)/6.0)); v=v*v*(3-2*v); cur=tuple(round(f+(g-f)*v,2) for f,g in zip(VIEWS['bell'],VIEWS['full']))
                raw=a+(b-a)*max(0,min(1,(now-clock)/d)) if d>0 else a
                show=(key,count,moving) if key and now-keyt<0.7 and not preview else None
                if lid=='a07' and now-t0>3.6: show=('four',min(3,int((now-t0-3.6)/0.55)),False)
                if lid=='a21' and key=='r' : pass
                state=(frame_at(raw),cur,show,vname in('fig','close') and not preview)
                same=(state[0],state[1],bool(show)); run=run+1 if same==prevsame else 0; prevsame=same
                if run>longest[0]: longest=(run,lid,round(now,1))
                if LO<=nframe<HI:
                    if state!=last[0]: last=(state,compose(*state))
                    enc.stdin.write(last[1])
                nframe+=1
            clock=end
        print(lid,nframe,flush=True)
    enc.stdin.close(); assert enc.wait()==0
    print('longest still %.1f s in %s at %.1f'%(longest[0]/FPS,longest[1],longest[2]))
    if part: return
    # voice
    rate=22050; track=np.zeros(int(rate*(nframe/FPS))+rate,dtype=np.float32)
    for lid,_,_ in P:
        w=wave.open('%s/voice/%s.wav'%(W,lid)); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)
        i=int((starts[lid]+0.3)*rate); track[i:i+len(x)]+=x
    track=track[:int(rate*nframe/FPS)]
    w=wave.open(W+'/build/voice.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
    w.writeframes(np.clip(track,-32768,32767).astype(np.int16).tobytes()); w.close()
    json.dump(starts,open(W+'/build/starts.json','w'))
    print('frames',nframe,nframe/FPS)
if __name__=='__main__': main()
