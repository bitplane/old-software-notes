"""write our own parts out again: CADL, DXF, DWG and a plot file. Every step checks the prompt first, and nothing is overwritten"""
from ck import *
def want(s,t):
    for _ in range(20):
        if t.lower() in (s.title()+' '+s.prompt()).lower(): return
        time.sleep(.15)
    raise Problem(f'wanted {t!r}, got {s.title()!r} {s.prompt()!r} {s.menu()}')
def load(s,name):
    s.home(); s.go('512'); time.sleep(.3)
    if 'Save current' in s.prompt(): s.f('1'); time.sleep(.3)
    want(s,'part file'); s.t(name); time.sleep(1); s.esc(2); want(s,'Choose MAIN'); 
def cadl(s,name):
    s.home(); s.go('541'); want(s,'CADL'); pr(s,'cadl'); s.t(name); time.sleep(.5)
    if s.menu()[:1]==['1 NO']: s.esc(3); raise Problem(name+' exists')
    want(s,'OUTPUT'); s.f('3'); time.sleep(1); pr(s,'all ent'); m=s.menu(); s.word('DONE') if '9 DONE' not in m else s.f('9'); time.sleep(.5); pr(s,'done'); s.home()
def out(s,name):
    """the open part as DXF and DWG. The save box offers the part's own name"""
    import os
    for key,kind in (('2','DXF'),('1','DWG')):
        f=os.path.expanduser(f'~/tmp/cadkey-learn/c/{kind.lower()}/{name.upper()}.{kind}')
        if os.path.exists(f): print(f,'exists, skipped'); continue
        s.home(); s.move(600,650); s.go('58'); s.f(key); time.sleep(.8); want(s,f'Choose {kind} option'); s.f('2'); want(s,f'Define {kind} file name'); time.sleep(.3)
        s.dlg(758,334); time.sleep(.5); want(s,f'Choose {kind} option'); print(name,kind,os.path.getsize(f) if os.path.exists(f) else 'NOT WRITTEN')
    s.home()
