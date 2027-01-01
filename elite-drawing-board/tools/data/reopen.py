"""reopen every drawing, picture it, export wmf emf mdp"""
import sys, os, time, glob, subprocess; from lib import *
XD = os.path.join(W, 'wineprefix/drive_c/x')
def click(x,y,w=.25): subprocess.run(['xdotool','mousemove',str(x),str(y)]); time.sleep(.08); subprocess.run(['xdotool','mousedown','1']); time.sleep(.08); subprocess.run(['xdotool','mouseup','1']); time.sleep(w)
def export(n, ext, letter):
    p = f'{XD}/{n}.{ext}'
    if os.path.exists(p): os.remove(p)
    click(45,31,.5); click(82,247,.3)
    if not waitfor(lambda: 'Export As' in title(), 20): raise RuntimeError('no export box')
    time.sleep(.6); click(737,441,.4); key(letter,.3); key('Return',.3); click(610,412,.3); key('ctrl+a',.15); ty(f'C:\\x\\{n}.{ext}'); key('Return',.5)
    if not waitfor(lambda: os.path.exists(p) and 'Export As' not in title(), 20): raise RuntimeError('no export ' + ext)
names = sorted(os.path.basename(f)[:-4] for f in glob.glob(W+'/wineprefix/drive_c/d/*.dbp'))
key('Escape'); key('Escape'); openf('C:\\d\\base.dbp','base.dbp')
for n in names:
    if n in ('base','line','line-xy') or os.path.exists(f'{W}/pics/{n}.done'): continue
    try:
        openf(f'C:\\d\\{n}.dbp', f'{n}.dbp'); time.sleep(.8)
        grab().save(f'{W}/pics/{n}.png')
        for ext, l in (('wmf','w'),('emf','e'),('mdp','m')): export(n, ext, l)
        click(1269,31,1.2)
        if f'[{n}.dbp]' in title(): click(642,393,1)
        open(f'{W}/pics/{n}.done','w').close(); print(n, 'ok', flush=True)
    except (Exception, SystemExit) as e:
        print(n, 'FAIL', e, flush=True); grab().save(f'{W}/shots/fail-{n}.png'); break
print('END', flush=True)
