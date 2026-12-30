import sys,os,time,re; sys.path.insert(0,os.path.dirname(__file__)); from vc import *
T0=time.time()
def log(n): show("%s t=%d"%(n,time.time()-T0)); shot("r3-"+n)
def cmd(l,w=3):
    "type the two menu letters once, wait for the menu to go; no blind retries"
    for t in (0,1):
        menu('cmd '+l); k(l,w)
        for i in range(8):
            if bitmap() or 'screen2=' not in scr(): return
            time.sleep(2)
        print('ignored, F1 and again:',l,flush=True); x('F1',0.6,5)
    print('NO REACTION to',l); log('noreact'); raise SystemExit(1)
def f1():
    x('F1',0.6,3)
    if bitmap(): x('F5',0.6,3); x('F1',0.6,3)
    menu('f1')
def pic(n,extra=4):
    "screenshot of the graphic screen"
    time.sleep(extra)
    if not bitmap(): x('F7',0.6,2)
    time.sleep(1); shot('r3-'+n); print('shot',n,'gfx',bitmap(),flush=True)
def new():
    cmd('cl',5); k('y',4); k('1{R}',5); k('2{R}',5); k('s',4)
    for i in range(4): k('{R}',4)
    menu('new')
def save(name):
    cmd('di',5); wait(r'validate',90); k('s',4); k(name+'{R}',6); menu('saved '+name); print('SAVED',name,flush=True)
def sheet3(out,names,c=3):
    sheet(out,['r3-'+n for n in names],c)
def view(n):
    "F7 from the menu, then F1 twice (one F1 leaves a state that ignores letters)"
    pic(n,2); x('F1',0.6,3); x('F1',0.6,3); menu('view')
