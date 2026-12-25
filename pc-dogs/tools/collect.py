"""collect.py - on the laptop: puts the fetched files into data/, checks each against the copy from before, the .CPS and the plot"""
import os,shutil,sys,subprocess,re
W=os.path.expanduser('~/tmp/pc-dogs-learn'); sys.path.insert(0,os.path.expanduser('~/src/old-software-notes/pc-dogs/tools')); sys.dont_write_bytecode=True
import pcdogs as P
from PIL import Image
A="EMPTY L2 TYPES TABLES PENS ARCS BENDS TEXT2 CORNER POINTS HATCH1 HATCH2 HATCHES GONE GONE2 MOVED PACK1 CHANGE COPIES MIRROR DIM1 DIM2 DIM3 DIM4 DIM5 DIM6 SCALE UNITS UNITM UNITI UNITF A4 VIEWS GRID BIG TILES2 SYMMAKE SYM1 SYM2 ROT2 SYMMAKE2 SYM3 DXF1 PLATE RACK RACK12".split()
bad=0
for n in A:
    f=f'{W}/final/{n}'; w=P.words(f); d=P.Drawing(w); c=P.words(f+'.CPS'); o=P.words(f'{W}/before/{n}')
    E=(100,499); diff=[(i//500+1,i%500+1,x,y) for i,(x,y) in enumerate(zip(w,o)) if x!=y and i not in E]      # those two count how often it was opened
    msg=[*d.notes]+(['CPS differs'] if any(x!=y for i,(x,y) in enumerate(zip(c,w)) if i not in E) else [])+([f'changed by reopening: {diff[:6]}'] if diff or len(w)!=len(o) else [])+([] if d.closed else ['left open'])
    if msg: print(n,msg); bad+=1
    for e in('','.CPS'): shutil.copyfile(f+e,f'{W}/data/{n}{e}')
    for e in('.PLT','.HP'):
        if os.path.exists(f+e): shutil.copyfile(f+e,f'{W}/data/{n}{e}')
    im=Image.open(f'{W}/shots/b_{n.lower()}.png').convert('RGB').quantize(16,dither=0); im.save(f'{W}/data/screen/{n}.png',optimize=True)
shutil.copyfile(f'{W}/f/SSPUBL.now',f'{W}/data/SSPUBL'); shutil.copyfile(f'{W}/par/PLAIN.DXF',f'{W}/data/PLAIN.DXF'); print(len(A),'drawings,',bad,'with something to say')
