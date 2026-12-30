#!/usr/bin/env python3
"""cut.py: clips/NN.avi + voice/NN.wav -> out/first-cadd-atari.mp4 (1920x1080, 30 a second)"""
import json,os,subprocess,wave,re,sys,struct,math
RATE=71.47
SPEED=1.3   # the pointer was recorded at half a hand's pace
def pngs(path):
    d=open(path,'rb').read(); i=d.find(b'movi')+4; out=[]
    while i+8<=len(d):
        cid=d[i:i+4]; n=struct.unpack('<I',d[i+4:i+8])[0]
        if cid not in (b'00dc',b'00db',b'01wb') or not n: break
        if cid!=b'01wb': out.append(d[i+8:i+8+n])
        i+=8+n
    return out
def pick(path,target):
    """30 a second, with stretches of an unchanged picture shortened until the clip is about as long as the line"""
    f=pngs(path); src=[f[min(len(f)-1,round(k*RATE*SPEED/30))] for k in range(int(len(f)*30/RATE/SPEED))]
    runs=[]
    for k,b in enumerate(src):
        if runs and src[runs[-1][0]]==b: runs[-1][1]+=1
        else: runs.append([k,1])
    cap=12
    while cap<600 and sum(min(n,cap+1) for _,n in runs)<=target: cap+=1
    keep=[a+j for a,n in runs for j in range(min(n,cap))]
    keep+=[keep[-1]]*max(0,target-len(keep))
    return [src[k] for k in keep],keep,len(src)
W=os.environ.get('FC_WORK',os.path.expanduser('~/work/first-cadd-atari')); E=W+'/edit'; O=W+'/out'
os.makedirs(E,exist_ok=True); os.makedirs(O,exist_ok=True)
FF=['timeout','900','nice','-n','10','ffmpeg','-y','-v','error']
WIDE='scale=1728:1080:flags=neighbor,pad=1920:1080:96:0:color=0x1d1d1d'
def close(x,y,w): return f'crop={w}:{w*9//16}:{x}:{y},scale=1920:1080:flags=neighbor'
TOP=(0,0,320); BOT=(0,220,320); MENU=(320,0,320); HALF=(0,49,480); LOW=(0,130,480)
# per cue: (start second, view) ; None is the whole screen
LAYOUT=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'layout.json')))
def run(*a): subprocess.run([*FF,*map(str,a)],check=True)
order=list(range(1,31))
parts=[]; timeline=[]; at=0.0
for n in order:
    c=f'{n:02d}'; clip=f'{os.environ.get("CLIPS",W+"/clips")}/{c}.avi'
    with wave.open(f'{W}/voice/{c}.wav') as f: voice=f.getnframes()/f.getframerate()
    imgs,keep,nf=pick(clip,int((voice+0.55)*30)+1); frames=len(imgs)
    seg=LAYOUT.get(c,[[0,None]])
    starts=[next((i for i,k in enumerate(keep) if k>=round(s*30/SPEED)),frames) for s,_ in seg]+[frames]
    chains=[]; labels=[]
    split=f'[0:v]split={len(seg)}'+''.join(f'[i{k}]' for k in range(len(seg)))
    chains.append(split)
    for k,(s,v) in enumerate(seg):
        vf=WIDE if v is None else close(*v)
        chains.append(f'[i{k}]trim=start_frame={starts[k]}:end_frame={starts[k+1]},setpts=PTS-STARTPTS,{vf},setsar=1[o{k}]')
    chains.append(''.join(f'[o{k}]' for k in range(len(seg)))+f'concat=n={len(seg)}:v=1:a=0[v]')
    out=f'{E}/{c}.mp4'
    subprocess.run([*FF,'-filter_threads','2','-f','image2pipe','-c:v','png','-framerate','30','-i','-','-filter_complex',';'.join(chains),'-map','[v]','-frames:v',str(frames),'-r','30','-c:v','libx264','-threads','4','-preset','fast','-crf','16','-pix_fmt','yuv420p','-video_track_timescale','30000',out],input=b''.join(imgs),check=True)
    wav=f'{E}/{c}.wav'
    run('-i',f'{W}/voice/{c}.wav','-af',f'adelay=250:all=1,aresample=48000,apad,atrim=end_sample={frames*1600}','-ac','1',wav)
    parts.append((out,wav)); timeline.append((c,at,frames/30,nf/30,voice)); at+=frames/30
    print(c,'%.1f clip %.1f voice %.1f'%(frames/30,nf/30,voice),flush=True)
open(E+'/v.txt','w').write(''.join(f"file '{v}'\n" for v,_ in parts))
open(E+'/a.txt','w').write(''.join(f"file '{a}'\n" for _,a in parts))
run('-f','concat','-safe','0','-i',E+'/a.txt','-c:a','pcm_s16le',E+'/mix.wav')
r=subprocess.run(['ffmpeg','-nostdin','-hide_banner','-i',E+'/mix.wav','-af','loudnorm=I=-16.5:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True,timeout=600)
m=json.loads(r.stderr[r.stderr.rindex('{'):r.stderr.rindex('}')+1])
ln=f"loudnorm=I=-16.5:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:linear=true,aresample=48000"
run('-f','concat','-safe','0','-i',E+'/v.txt','-i',E+'/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af',ln,'-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart','-map_metadata','-1',O+'/first-cadd-atari.mp4')
open(E+'/timeline.tsv','w').write(''.join('%s\t%.2f\t%.2f\t%.2f\t%.2f\n'%t for t in timeline))
print('total %.1f s'%at)
