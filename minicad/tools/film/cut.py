"""cut.py TAKE OUT.mp4 [edit.json]: the take's pictures, pointer and zooms at 30 a second, with the lines from voice/NAME.wav.
The film opens on the finished drawing (the take's last picture) until the line 'scale'. Where nothing changes, the camera
creeps in slowly, so no picture stands still. edit.json: {"open": [[x,y,w],[x,y,w]], "cuts": [[from,to],...]} in take seconds."""
import sys, os, json, subprocess, bisect
from PIL import Image
take,out=sys.argv[1:3]; E=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
L=json.load(open(f'{take}/log.json')); ev=L['ev']; end=L['end']+1.0
fr=[e for e in ev if 'img' in e]; ft=[e['t'] for e in fr]; zs=[(0,[0,0,1024],.1)]+[(e['t'],e['zoom'],e['dur']) for e in ev if 'zoom' in e]
cur={k:(Image.open(f'{take}/cur_{k}.png').convert('RGBA'),v) for k,v in L['curs'].items()}; im={}
if E.get('tail'):
    import wave
    w=wave.open(f"voice/{E['tail']}.wav"); d=w.getnframes()/w.getframerate()
    L['segs'].append(dict(name=E['tail'],t=round(L['end']+.3,3),gap=0)); zs.append((L['end'],E['tail_zoom'],d)); end=L['end']+d+1.6
T0=[s['t'] for s in L['segs'] if s['name']=='scale'][0]
O=E.get('open',[[0,0,1024],[130,60,760]])
def cam(t):
    a=zs[0][1]
    for z,r,d in zs:
        if t<z: break
        k=min(1,(t-z)/d); k=k*k*(3-2*k); a=[p+(q-p)*k for p,q in zip(a,r)]
    return a
inp=[]; flt=[]
for i,s in enumerate(L['segs']):
    inp+=['-i',f"voice/{s['name']}.wav"]; ms=int(s['t']*1000)+50; flt.append(f'[{i+1}:a]aresample=48000,adelay={ms}|{ms}[a{i}]')
n=len(L['segs']); flt.append(''.join(f'[a{i}]' for i in range(n))+f'amix=inputs={n}:normalize=0,loudnorm=I=-16.5:TP=-2.5:LRA=11,apad[a]')
p=subprocess.Popen(['nice','-n','10','ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-',*inp,'-filter_complex',';'.join(flt),'-map','0:v','-map','[a]',
 '-t',str(end),'-c:v','libx264','-threads','4','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
prev=None; last=None; still=0.0; push=0.0
def load(h):
    if h not in im:
        if len(im)>40: im.clear()
        im[h]=Image.open(f'{take}/{h}.png').convert('RGB')
    return im[h]
for f in range(int(end*30)):
    t=f/30
    if t<T0:
        k=t/T0; r=[a+(b-a)*k for a,b in zip(*O)]
        g=load(fr[-1]['img']).resize((1920,1080),Image.LANCZOS,box=(r[0],r[1],r[0]+r[2],r[1]+r[2]*9/16)); p.stdin.write(g.tobytes()); continue
    i=max(0,bisect.bisect_right(ft,t)-1); a=fr[i]; b=fr[min(i+1,len(fr)-1)]
    k=0 if b['t']-a['t']>.2 or b['t']<=a['t'] else min(1,(t-a['t'])/(b['t']-a['t']))
    x,y=a['x']+(b['x']-a['x'])*k,a['y']+(b['y']-a['y'])*k; r=cam(t)
    now=(a['img'],round(x),round(y),tuple(round(v) for v in r))
    still=still+1/30 if now==last else 0.0; last=now
    push=min(.14,push+.022/30) if still>.6 else (max(0,push-.05/30) if still<.2 else push)
    if push>0:   # creep in toward the pointer, keeping it in the same place on the screen
        fx=min(max((x-r[0])/r[2],.2),.8); fy=min(max((y-r[1])/(r[2]*9/16),.2),.8); w=r[2]*(1-push)
        r=[r[0]+(r[2]-w)*fx,r[1]+(r[2]-w)*9/16*fy,w]
    key=(a['img'],round(x,1),round(y,1),tuple(r))
    if prev is None or prev[0]!=key:
        z=1920/r[2]; g=load(a['img']).resize((1920,1080),Image.LANCZOS,box=(r[0],r[1],r[0]+r[2],r[1]+r[2]*9/16))
        c,(hx,hy)=cur[a['cur']]; q=max(1.6,z*.8); c=c.resize((int(c.width*q),int(c.height*q)),Image.LANCZOS)
        g.paste(c,(int((x-r[0])*z-hx*q),int((y-r[1])*z-hy*q)),c); prev=(key,g.tobytes())
    p.stdin.write(prev[1])
p.stdin.close(); sys.exit(p.wait())
