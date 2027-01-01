# todxf.py NAMES... - with the DXF converter running: writes C:\D\NAME.DXF from each C:\D\NAME.PRT
import sys,os; sys.path.insert(0,os.path.expanduser('~/work/megacad/fine')); from mc import *
for n in sys.argv[1:]:
    if os.path.exists(f'{C}/F/{n}.DXF'): print('exists',n); continue
    click(25,37); nap(.5); click(60,74); nap(1); typ(f'C:\\F\\{n}.PRT'); nap(.2); click(32,312); nap(.8)
    click(140,289); key('Home','shift+End'); typ(f'C:\\F\\{n}.DXF'); nap(.2); shot('dxf'); click(32,312); nap(1.3)
    ok=os.path.exists(f'{C}/F/{n}.DXF'); print(n,ok,flush=True)
    if not ok: shot('lost'); break
