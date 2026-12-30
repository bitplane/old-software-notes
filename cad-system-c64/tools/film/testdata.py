"""After the film: restart, reopen the drawing the film saved, save it in the other three formats; restart again and reopen
each. Pictures go to shots/td_*.png, the files to out/. Runs inside tools/sandbox."""
import os,sys,shutil; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from c64 import *
from cad import *
import film
shutil.copy(W+'/take.d64',W+'/save.d64'); os.makedirs(W+'/out',exist_ok=True)
def boot():
    c=C64(W+'/cadv3.d64',W+'/save.d64'); f=film.Film(c,voice=False); film.quick(f); c.fastdisk(0); return c,f
def command(f,k,fire=False,name='BARN LIGHT'):
    f.load(k,see=0)
    if fire: f.c.frame(120); f.fire(40)
    film.typk(f,name); f.key(b'\r',10); film.wait(f,'PRESS',30); f.load(b'L',see=0); f.c.frame(60)
c,f=boot()
command(f,b'\xb2'); c.png('td_hr'); print('hr',flush=True)
command(f,b'\xae'); print('dd',flush=True)
command(f,b'\xbf'); print('jj',flush=True)
command(f,b'\xbb',True); print('rle',flush=True)
c.quit()
F=files(W+'/save.d64')
for n,b in F.items():
    s=n.decode('latin1').lower(); print(repr(s),len(b))
c,f=boot()
for kind,k in (('dd',b'\xb6'),('jj',b'\xb0'),('rle',b'\xb1')):
    f.key(b'\x93',60); command(f,k,kind=='rle'); c.png('td_'+kind); print(kind,'reopened',flush=True)
c.quit(); print('DONE')
