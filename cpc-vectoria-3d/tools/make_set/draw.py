"""draw.py [-r] NAME... : write the step list of each drawing (-r: the reopen list, which loads it after a fresh start)."""
import sys,os,shutil; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from vg import S,W
from set import D
MULTI=('ORDER','OBJFORTY','OBJ5','OBJEFF','SCENE3','OBJ2','TWOOBJ','OBJ1OF2','COPY2','COPYFLIP','COPYMOVE')
if __name__=='__main__':
    reopen=sys.argv[1]=='-r'
    for n in sys.argv[2 if reopen else 1:]:
        s=S(); s.boot()
        if reopen:
            s.load(n.lower()); s.w(90 if n=='MANY' else 3); s.snap(n)
            if n in MULTI: s.nuobj({'OBJ5':5,'OBJFORTY':40}.get(n,2)); s.snap(n+'-obj2')
            if n.startswith('SCENE'):
                if n!='SCENE3': s.nuobj(2)
                s.menu(7); s.menu(4,8); s.snap(n+'-scene')
            s.write('o_'+n)
        else: D[n](s); s.snap(n); s.save('a0b1c2d3' if n=='NAME0' else n.lower()); s.snap(n+'-saved'); s.write(n)
