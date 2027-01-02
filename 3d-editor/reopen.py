"""reopen.py NAME... - opens each saved scene from the command line, takes its pictures, saves it again into Again."""
from mk import *
SHAPES=('extrude','matrix','sweep')
def W(n): go('m:700,680','w:.5',f's:{n},103,47,450,320')
def star(c): go('k:F12','w:1',f't:{c}','k:Return','w:1','k:Return','w:2.5')
def preview(n):
    go('c:300,60','n:250,150','w:.4','m:305,242','w:.4','m:350,242','m:350,374','w:.5','c:350,374','w:12',f's:pre-{n},0,22,640,512','k:space','w:4')
for n in (sys.argv[1:] if __name__=="__main__" else []):
    star('Filer_Run HostFS::HostFS.$.Data.'+n); go('g:300,386,300,60','w:.8')
    W(f'r-{n}-persp'); go('c:300,60','k:F3','w:.7',f'u:HostFS::HostFS.$.Again.{n}','k:Return','w:1.2')
    view('xy'); W(f'r-{n}-xy')
    if n.startswith(SHAPES): view('iso'); W(f'r-{n}-iso')
    if n.startswith('lamp'): view('xz'); W(f'r-{n}-xz')
    if n in ('colour-diffuse','painted-moss'): view('persp'); preview(n)
    if n=='two-planes':
        for v in ('persp','xy','yz','xz','iso'): view(v); export('draw',f'{n}-{v}')
        view('persp'); export('qrtd',n+'-qrtdir'); view('persp'); export('baud',n+'-baudir')
    close(); print(n,'done',flush=True)
