"""The cut: stills + pointer + zooms + voice. render.py OUT.mp4  (run on the host from the work folder)
Each cue's events are laid out at a human pace; sync words are placed by their position in the line; the voice starts with the cue.
take/SECTION.json holds the events; a cue in a later section replaces the same cue in an earlier one.
Cues 01 and 26 are cut from the frames Anim8or itself rendered (frames/). Four parts are encoded at once, one thread each."""
import json,os,subprocess as sp,sys,math,glob
from multiprocessing import Process
from PIL import Image,ImageDraw
J=os.path.dirname(os.path.abspath(__file__)); FPS=30
text=dict(l.rstrip('\n').split('\t',1) for l in open(J+'/script.txt'))
def wavlen(f): return float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
cues={}; cur=None
# looked at the first cut: these zooms cut dialogs or the drawing off
def tune(s,ev):
    FULL=dict(e='zoom',cx=640,cy=360,w=1280)
    for e in ev:
        if e['e']!='zoom': continue
        z=(e['cx'],e['cy'],e['w'])
        if z==(320,222,640): e.update(cx=430,cy=245,w=870)          # material editor, down to the B field
        elif z==(320,180,640) and s in 'KL': e.update(cx=480,cy=292,w=1040)   # camera and environment dialogs
        elif z==(310,174,620): e.update(cx=430,cy=245,w=870)        # movie dialog
        elif z==(480,450,960): e.update(FULL)
        elif z==(670,290,800): e.update(FULL)          # the sketching in the air: keep the tools in sight
    if s=='C':      # a look at the new, empty object while he says he'll draw it standing up
        c=next(i for i,e in enumerate(ev) if e['e']=='cue' and e['id']=='10')
        j=next(i for i in range(c,len(ev)) if ev[i]['e']=='sync' and ev[i]['w']=='I draw')
        ev.insert(j+1,FULL); ev.insert(j,dict(e='zoom',cx=640,cy=387,w=900))
    if s=='C':      # hold the red patch before OK
        c=next(i for i,e in enumerate(ev) if e['e']=='cue' and e['id']=='11')
        k=max(i for i,e in enumerate(ev) if i>c and e['e']=='key' and any(x['e']=='zoom' and x['w']==870 for x in ev[c:i]))
        m=next(i for i in range(k,len(ev)) if ev[i]['e']=='move'); ev.insert(m,dict(e='wait',s=1.3))
    for e in ev:
        if e.get('w')=='Save it': e['w']='save it'
    if s=='P':      # close on the file name, then back
        i=next(i for i,e in enumerate(ev) if e['e']=='sync')
        ev=[dict(e='zoom',cx=300,cy=169,w=600)]+ev[:i]+[FULL]+ev[i:]
    if s=='Q':      # the rendering: every fourth picture is enough
        i=max(i for i,e in enumerate(ev) if e['e']=='zoom'); tail=ev[i+1:]; pics=[e for e in tail if e['e']=='img']
        keep=pics[::4]+[pics[-1]]; out=[]
        for e in keep: out+=[e,dict(e='wait',s=.3)]
        ev=ev[:i+1]+out
    return ev
for s in 'ABCFGHIKLMNPQ':
    if os.path.exists(f'{J}/take/{s}.json'):
        for e in tune(s,json.load(open(f'{J}/take/{s}.json'))):
            if e['e']=='cue': cur=e['id']; cues[cur]=[]
            elif cur: cues[cur].append(e)
frames=sorted(glob.glob(J+'/frames/*.jpg'))[:48]
assert len(frames)==48,'need the 48 rendered frames'
ease=lambda a:a*a*(3-2*a)
t=0; end=0; pos=(640,360); imgs=[]; path=[]; zooms=[(0,640,360,1280)]; downs=[]; voice=[]; marks={}; clips=[]
def at(cue,w,t0,L):
    p=text[cue].find(w); assert p>=0,(cue,w); return t0+L*p/len(text[cue])
def play(t,a,b):
    step=1 if b>a else -1
    for k in range(a,b+step,step): imgs.append((t,frames[k])); t+=1/24
    return t
for cue in text:
    t=max(t,end)+(.45 if voice else .5); t0=t; f=f'{J}/voice/{cue}.wav'; L=wavlen(f); end=t0+L; voice.append((t0,f)); marks[cue]=t0
    if cue=='01':
        clips.append((0,end+.2,'open')); imgs.append((0,frames[0]))
        play(2.0,0,24); play(4.8,24,0); play(6.8,0,24); continue
    if cue=='26':
        clips.append((t0-.2,end+2.2,'close')); imgs.append((t0-.2,frames[0]))
        u=at(cue,'Flag up',t0,L); play(u-.1,0,24); d=at(cue,'Nine inches',t0,L); play(d-.9,24,0); play(d+.6,0,24); end+=1.8; continue
    assert cue in cues,('cue not recorded',cue)
    zooms.append((t-.3,640,360,1280)) if cue=='02' else None
    q={'11':.62,'19':.8,'21':.8,'24':.82}.get(cue,1)      # brisker where the hands lag behind the words
    for e in cues[cue]:
        k=e['e']
        if k=='sync': t=max(t,at(cue,e['w'],t0,L)-.5)
        elif k=='img': imgs.append((t,f"{J}/take/{e['f']}"))
        elif k in('move','dragto'):
            d=math.dist(pos,(e['x'],e['y'])); dt=.09 if k=='dragto' else (min(1.0,.3+d/900)*q if d>0 else .05); path.append((t,t+dt,pos,(e['x'],e['y']))); pos=(e['x'],e['y']); t+=dt
        elif k=='down': downs.append(t); t+=.12*q
        elif k=='up': t+=.14*q
        elif k=='key': t+=.12*q
        elif k=='wait': t+=e['s']
        elif k=='zoom': zooms.append((t,e['cx'],e['cy'],e['w'])); t+=.25
        elif k=='anim':
            if cue=='19': zooms.append((t,670,200,520))
            for n in range(2 if cue=='19' else 1):
                for f in e['f']: imgs.append((t,f"{J}/take/{f}")); t+=1/24
                if cue=='19' and n==0: t+=.5
total=max(t,end)+.3
imgs.sort(key=lambda x:x[0]); N=int(total*FPS)
C=Image.new('RGBA',(40,56),(0,0,0,0)); ImageDraw.Draw(C).polygon([(2,2),(2,42),(12,33),(19,50),(27,46),(20,30),(33,30)],fill='white',outline='black',width=3)
def clamp(x,y,w):
    h=w*9/16; return (min(max(x,w/2),1280-w/2)-w/2,min(max(y,h/2),720-h/2)-h/2,w,h)
# one pass to decide what every frame shows
plan=[]; ii=pi=zi=di=0; name=imgs[0][1]; p=(640,360); cam=[640,360,1280]; a=list(cam); b=list(cam); zt=-9; still=0; drift=1.0
for n in range(N):
    t=n/FPS; changed=False
    while ii<len(imgs) and imgs[ii][0]<=t: changed|=name!=imgs[ii][1]; name=imgs[ii][1]; ii+=1
    while zi<len(zooms) and zooms[zi][0]<=t:
        z=zooms[zi]; zi+=1
        if list(z[1:])!=b: a=[cam[0],cam[1],cam[2]*drift]; b=list(z[1:]); zt=t; drift=1.0
    q=ease(min(1,(t-zt)/.8)); cam=[a[j]+(b[j]-a[j])*q for j in range(3)]
    while pi<len(path) and path[pi][1]<=t: p=path[pi][3]; pi+=1
    ptr=p
    if pi<len(path) and path[pi][0]<=t:
        s0,s1,u,v=path[pi]; s=(t-s0)/(s1-s0); s=ease(s) if s1-s0>.1 else s
        ptr=(u[0]+(v[0]-u[0])*s,u[1]+(v[1]-u[1])*s); changed|=math.dist(u,v)>150
    while di<len(downs) and downs[di]+.3<=t: di+=1
    ring=di<len(downs) and downs[di]<=t
    clip=next((c for c in clips if c[0]<=t<c[1]),None)
    if clip:
        g=(t-clip[0])/(clip[1]-clip[0])
        w=1280-60*g
        plan.append((name,None,False,clamp(640,350,w))); cam=[640,360,1280]; a=list(cam); b=list(cam); continue
    still=0 if (changed or ring or q<1) else still+1
    if still>1.8*FPS: drift=max(.88 if cam[2]>1270 else .945,drift-.03/FPS)
    else: drift+=(1-drift)*.04
    bx,by,bw,bh=clamp(cam[0],cam[1],cam[2]); w=bw*drift; h=w*9/16      # creep in; a dialog at the top left edge stays whole
    plan.append((name,(round(ptr[0]),round(ptr[1])),ring,(bx if bx<1 else bx+(bw-w)/2,by if by<1 else by+(bh-h)/2,w,h)))
def part(k,lo,hi):
    ff=sp.Popen(['nice','-n','10','ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-','-c:v','libx264','-crf','19','-preset','medium','-threads','1','-pix_fmt','yuv420p',f'{J}/part{k}.mp4'],stdin=sp.PIPE)
    cur=None; last=None
    for name,ptr,ring,(x,y,w,h) in plan[lo:hi]:
        key=(name,ptr,ring,x,y,w)
        if key!=last:
            if cur is None or cur[0]!=name: cur=(name,Image.open(name).convert('RGB'))
            sx=cur[1].width/1280
            fr=cur[1].resize((1920,1080),Image.BICUBIC,box=(x*sx,y*sx,(x+w)*sx,(y+h)*sx))
            if ptr:
                s=1920/w; px,py=int((ptr[0]-x)*s),int((ptr[1]-y)*s)
                if ring: ImageDraw.Draw(fr).ellipse([px-24,py-24,px+24,py+24],outline=(255,220,0),width=5)
                fr.paste(C,(px-2,py-2),C)
            buf=fr.tobytes(); last=key
        ff.stdin.write(buf)
    ff.stdin.close(); ff.wait()
if __name__=='__main__':
    OUT=sys.argv[1]
    json.dump(dict(total=total,marks=marks),open(J+'/marks.json','w'))
    if len(sys.argv)<3:
        ps=[Process(target=part,args=(k,N*k//4,N*(k+1)//4)) for k in range(4)]
        for p_ in ps: p_.start()
        for p_ in ps: p_.join()
    open(J+'/parts.txt','w').write(''.join(f"file 'part{k}.mp4'\n" for k in range(4)))
    cmd=['nice','-n','10','ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',J+'/parts.txt']
    for _,f in voice: cmd+=['-i',f]
    fc=''.join(f'[{i+1}:a]aresample=48000,adelay={int(a_*1000)}:all=1[a{i}];' for i,(a_,_) in enumerate(voice))+''.join(f'[a{i}]' for i in range(len(voice)))+f'amix=inputs={len(voice)}:normalize=0,apad,atrim=0:{N/FPS},loudnorm=I=-16.3:TP=-2.2:LRA=11,aresample=48000[a]'
    cmd+=['-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart','-map_metadata','-1','-shortest',OUT]
    sp.run(cmd,check=True); print('length',round(total,1))
    print(' '.join(f'{c}@{round(v,1)}' for c,v in marks.items()))
