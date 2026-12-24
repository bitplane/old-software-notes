"""names.py - on EMU_HOST: all words that the program shows in the frames that the film uses, below the cropped title bar"""
import json,subprocess,sys,collections
from multiprocessing import get_context
from PIL import Image
from studio import *
J=json.load(open(D+'/plan/timeline.json')); use=collections.defaultdict(set)
for sc,a,b,s,e in J['tl']:
    if sc[0]!='s' or sc=='sheet': continue
    for n in range(round((e-s)*30)+2): use[sc].add(round((a+(b-a)*min(1,n/30/(e-s)))*30) if e>s else round(a*30))
def f(x):
    sc,n,b=x; im=Image.frombytes('RGB',(1024,768),b); return [(w[0],sc,n) for w in words(im,(0,24,1024,768))]
def frames():
    for sc in sorted(use):
        p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',f'{D}/rec/{sc}.mkv','-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=1<<22); n=0; l=None
        while len(b:=p.stdout.read(1024*768*3))==1024*768*3:
            if n in use[sc] and n%5==0 and b!=l: yield sc,n,b; l=b
            n+=1
out={}; k=0
with get_context('fork').Pool(8) as p:
    for r in p.imap(f,frames(),4):
        k+=1
        for t,sc,n in r: out.setdefault(t,(sc,n))
print(k,'frames read'); print(' | '.join(sorted(t for t in out if any(c.isalpha() for c in t) and len(t)>2)))
