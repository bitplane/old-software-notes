"""Restart, open every NAME given again, picture it (shots/re/NAME.png) and plot it to NAME.plt."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from g import *
(W/'shots/re').mkdir(exist_ok=True)
def settle(limit=90):
    "wait until the screen stops changing"
    last=None; t=time.time()
    while time.time()-t<limit:
        d=subprocess.run(['import','-display',':468','-window','root','-crop','600x360+2+20','rgb:-'],capture_output=True).stdout
        if d==last: return
        last=d; time.sleep(1.5)
def plotted(p, limit=150):
    size=-1; t=time.time()
    while time.time()-t<limit:
        time.sleep(2.5)
        s=p.stat().st_size if p.exists() else 0
        if s and s==size: break
        size=s
    settle()
quit(); start('ZZ.000')
for n in sys.argv[1:]:
    t=time.time()
    read(n+'.000'); settle()
    if n in ('W09','W45','MIX'): preset(LINES,(459,210))
    preset(PLOT,(407,219))
    park(); shot('re/'+n, .8)
    menu('File',156,1.2); click(315,240,w=1.0); plotted(W/'st'/(n+'.plt'))
    if n in ('W09','W45','MIX'): preset(LINES,(1108-649,210)) if False else None
    print(n, (W/'st'/(n+'.plt')).exists(), int(time.time()-t), flush=True)
quit()
print('END', flush=True)
