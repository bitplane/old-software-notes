"""names.py - on EMU_HOST: looks for the title of the project list, and for the author's name, in every frame. Prints where they are in the recordings, and whether any of those frames is in the film"""
import json,subprocess,os,collections
import numpy as np
from PIL import Image
D=os.path.expanduser('~/desi-film'); J=json.load(open(D+'/plan/timeline.json')); use=collections.defaultdict(set)
for sc,a,b,s,e in J['tl']:
    if sc in ('s1','s2','s3','s4'):
        for n in range(round((e-s)*30)+2): use[sc].add(round((a+(b-a)*min(1,n/30/(e-s)))*30) if e>s else round(a*30))
bits=lambda im: (np.asarray(im.convert('L'))>150).astype(np.uint8)
o=Image.open(D+'/shots/o0.png'); W=dict(projects=bits(o.crop((524,376,656,392))),author=bits(o.crop((452,6,562,20))))
def has(a,p):
    r=int(np.argmax(np.abs(np.diff(p.astype(int),axis=1)).sum(1))); k=p[r].tobytes(); w=a.shape[1]; q=a.tobytes(); i=q.find(k)
    while i>=0:
        y,x=divmod(i,w); y-=r
        if 0<=y<=a.shape[0]-p.shape[0] and x+p.shape[1]<=w and (a[y:y+p.shape[0],x:x+p.shape[1]]!=p).mean()<.03: return True
        i=q.find(k,i+1)
    return False
print('in the test picture',{n:has(bits(o),p) for n,p in W.items()})
for sc in ('s1','s2','s3','s4'):
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',f'{D}/rec/{sc}.mkv','-vf','fps=30','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE,bufsize=1<<22); n=0; H={k:[] for k in W}; bar=0
    while len(b:=p.stdout.read(1024*768))==1024*768:
        a=(np.frombuffer(b,np.uint8).reshape(768,1024)>150).astype(np.uint8); bar+=has(a[:24],W['author'])
        for k,q in W.items():
            if has(a[24:],q): H[k].append(n)
        n+=1
    print(sc,n,'frames,',len(use[sc]),'in the film. Author in the cropped bar:',bar,{k:(len(v),'from',v[0],'to',v[-1],'IN THE FILM:',len(set(v)&use[sc])) if v else 0 for k,v in H.items()},flush=True)
