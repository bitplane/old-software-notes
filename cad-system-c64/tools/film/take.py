"""take.py [N]: the whole film into raw/take.pkl, with a snapshot and the film's state after every part, so that a part that
fails can be run again from the one before (N = its number). Runs inside tools/sandbox."""
import sys,os,pickle,time,shutil,traceback; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from c64 import *
from cad import *
import film
start=int(sys.argv[1]) if len(sys.argv)>1 else 0
if not start: shutil.copy(W+'/letters.d64',W+'/take.d64')
c=C64(W+'/cadv3.d64',W+'/take.d64')
f=film.Film(c,W+'/raw/take.pkl'); t=time.time()
if start:
    st=pickle.load(open(W+'/raw/ck%d.pkl'%(start-1),'rb'))
    c.frame(400); c.undump(W+'/raw/ck%d.vsf'%(start-1)); f.__dict__.update(st)
    if film.PARTS[start-1].__name__ not in ('names','filament','keep'): c.fastdisk(1)
for i in range(start,len(film.PARTS)):
    p=film.PARTS[i]
    try: p(f)
    except BaseException:
        c.png('err'); print(f.text(),flush=True); raise
    f.save(); c.png('p%d_%s'%(i,p.__name__))
    pickle.dump({k:v for k,v in f.__dict__.items() if k not in ('c','out')},open(W+'/raw/ck%d.pkl'%i,'wb'))
    print(i,p.__name__,'film',round(len(f.seq)/30,1),'s, wall',round(time.time()-t),'frames',c.n,flush=True)
c.quit(); print('DONE',flush=True)
