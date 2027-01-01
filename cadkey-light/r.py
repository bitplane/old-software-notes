"""r.py NAME... - opens each saved part again, checks its name in the save prompt, takes the picture, writes DXF and DWG"""
import sys,os,time
from ck import *
from d import D_
AUTO={'line-neg','line-big','line-tny','many','circ-v2','view7','dim-h','dim-th5','dim-dec1','txt-long'}|{'unit-'+u for u in('mm','in','ft','cm','yd','m')}
def want(s,t):
    for _ in range(25):
        if t.lower() in (s.title()+' '+s.prompt()).lower(): return
        time.sleep(.15)
    raise Problem(f'wanted {t!r}, got {s.prompt()!r}')
def out(s,n):
    for key,kind in(('2','DXF'),('1','DWG')):
        f=f'{D_}/c/{kind.lower()}/{n.upper()}.{kind}'
        if os.path.exists(f): continue
        s.home(); s.move(600,650); s.go('58'); s.f(key); time.sleep(.8); want(s,f'Choose {kind} option'); s.f('2'); want(s,f'Define {kind} file name'); time.sleep(.3)
        s.dlg(758,334); time.sleep(.5); want(s,f'Choose {kind} option')
        if not os.path.exists(f): raise Problem(kind+' not written')
        s.home()
s=Studio(speed=6); os.makedirs(D_+'/s/pics',exist_ok=True)
s.key('space'); time.sleep(1.5); s.t('empty'); time.sleep(1.2); s.esc(2); s.press(); time.sleep(.5)
for n in sys.argv[1:]:
    try:
        s.home(); s.f('512'); time.sleep(.3)
        if 'Save current' in s.prompt(): s.f('1'); time.sleep(.3)
        want(s,'load'); s.t(n); time.sleep(1); s.esc(2); want(s,'Choose MAIN')
        s.go('511'); time.sleep(.3); q=s.prompt(); s.home()
        if '('+n.lower()+'.prt)' not in q.lower(): raise Problem('wrong part: '+q)
        if n in AUTO: s.auto(); time.sleep(.3)
        s.key('Control_L+r'); time.sleep(.6); grab().save(f'{D_}/s/pics/{n}.png')
        out(s,n); print('OK',n,q,flush=True)
    except Problem as e: print('PROBLEM',n,e,flush=True); grab().save(f'{D_}/shots/problem-{n}.png'); break
s.close()
