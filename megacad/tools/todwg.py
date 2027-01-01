# todwg.py NAMES... - with the DWG converter running (AutoCAD 12 is its setting): C:\F\NAME.DWG from C:\F\NAME.PRT
import sys,os; sys.path.insert(0,os.path.expanduser('~/work/megacad/fine')); from mc import *
for n in sys.argv[1:]:
    if os.path.exists(f'{C}/F/{n}.DWG'): print('exists',n); continue
    click(25,37); nap(1); move(52,80); nap(.3); click(52,80); nap(1.5); typ(f'C:\\F\\{n}.PRT'); nap(.2); click(32,312); nap(1)
    click(140,289); key('Home','shift+End'); typ(f'C:\\F\\{n}.DWG'); nap(.2); shot('dwg'); click(32,312); nap(2.5)
    ok=os.path.exists(f'{C}/F/{n}.DWG'); print(n,ok,flush=True)
    if not ok: shot('lost'); break
