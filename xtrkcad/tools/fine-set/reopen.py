import sys,os,subprocess as sp
from drv import *
from names import N
def bad(): return any(t[1] in ('Program Error','Wine Debugger') for t in titles())
def restart():
    sp.run(['bash',W+'/s/restart.sh'],timeout=200)
def openf(n):
    menu(14,48)
    if not wait_title('Open',10): menu(14,48); wait_title('Open',10)
    filedlg('C:\\work\\'+n)
    for i in range(20):
        t=main_title()
        if t and t.endswith(' - '+n): return True
        sl(.3)
    return False
codes=sys.argv[1:] or [c for c in N if os.path.exists(WORK+'/'+c+'.xtc')]
closepal()
for c in codes:
    for k in ('xti','bmp'):
        if os.path.exists(WORK+'/'+c+'.'+k): os.remove(WORK+'/'+c+'.'+k)
    if bad(): print('RESTART before',c); restart()
    if not openf(c+'.xtc'): print('OPENFAIL',c,main_title(),[t[1] for t in titles()]); restart(); 
    if main_title() and not main_title().endswith(c+'.xtc') and not openf(c+'.xtc'): print('SKIP',c); continue
    sl(1.5); shot('r_'+c,'1100x720+0+50')
    if bad(): print('CRASH after open',c); continue
    menu(14,159)
    if wait_title('BitMap',10):
        click(615,479); key('Home'); key('shift+End'); typ('5'); key('Tab'); click(711,432,t=1); filedlg('C:\\work\\'+c+'.bmp'); sl(.8)
    if bad(): print('CRASH bmp',c); continue
    edit(SELALL); sl(.5); edit(EXPORT); sl(.6)
    if extra() and not bad(): filedlg('C:\\work\\'+c+'.xti'); sl(.3)
    print('done',c,'bmp' if os.path.exists(WORK+'/'+c+'.bmp') else '-','xti' if os.path.exists(WORK+'/'+c+'.xti') else '-',[t[1] for t in extra()],flush=True)
