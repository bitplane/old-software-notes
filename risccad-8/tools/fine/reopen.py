#!/usr/bin/env python3
"""reopen.py LISTFILE - after a restart: open each drawing again, take the program's own picture (shots/re/NAME.png), close it.
A name with * after it is shown with "Scale to window" instead of at 100%. Waits for the drawing's window to come and to go."""
import sys,os,time,subprocess,dr
from PIL import Image
b=dr.b; os.makedirs(dr.W+'/shots/re',exist_ok=True)
def isopen():
    b.do('s:look'); return Image.open(dr.W+'/shots/look.png').convert('RGB').getpixel((65,125))!=GREY
def wait(v,s):
    t=time.time()
    while time.time()-t<s:
        if isopen()==v: return True
        time.sleep(.5)
    return False
b.do('s:look'); GREY=Image.open(dr.W+'/shots/look.png').convert('RGB').getpixel((500,965)) if False else (119,119,119)
def shut():
    for i in range(4):
        if not isopen(): return
        b.do('c:75,100'); wait(False,6)
for n in open(sys.argv[1]).read().split():
    fit=n.endswith('*'); n=n.rstrip('*'); shut()
    for i in range(3):
        for q in ('k:F12','w:1','t:filer_run HostFS::HostFS.$.F.'+n,'k:Return','w:.8','k:Return'): b.do(q)
        if wait(True,20): break
    else: print('NOT OPENED',n,flush=True); continue
    time.sleep(1.5)
    if fit:
        for q in ('c:700,940','m:500,500','k:F11','w:1.5','c:%s'%os.environ.get('FIT','0,0'),'w:2.5'): b.do(q)
    b.do('m:900,1010'); time.sleep(1); b.do('s:re/'+n); shut(); print(n,flush=True)
print('DONE',flush=True)
