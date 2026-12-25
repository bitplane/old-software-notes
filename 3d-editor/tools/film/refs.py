"""refs.py NAME - off camera, after a restart: opens a scene again, takes the pictures in every view, exports it, saves it once more to compare, and shows Preview"""
import sys,os; sys.path.insert(0,os.path.expanduser('~/tmp/3d-editor-learn/tools'))
from ed import *
n=sys.argv[1]
def cmd(c): go('k:F12','w:.8','t:'+c,'k:Return','w:.5','k:Return','w:1.5')
for d in('Drawings','Base'): cmd('Filer_CloseDir HostFS::HostFS.$.'+d)
cmd(f'Filer_Run HostFS::HostFS.$.Drawings.{n}'); go('w:2','g:300,386,300,60','w:.6')
go('s:'+n+'-opened')
for v in('persp','xy','yz','xz','iso'):
    view(v); shot(f'{n}-{v}')
    if v=='persp': go('w:12')      # with the viewer inside the drawing, the menu only opens once all lines are there
    if v in('xy','iso','persp'): export('draw',f'{n}-{v}')
export('qrt',n+'-qrt'); export('bau',n+'-bau'); go('w:2')
view('persp'); save(n+'-re'); shot(n+'-done','0,0,1024,790')
go('n:250,150','w:.4','m:305,242','w:.4','m:350,242','m:350,376','c:352,376','w:45',f's:{n}-preview,0,22,640,512','k:space','w:1.5')
