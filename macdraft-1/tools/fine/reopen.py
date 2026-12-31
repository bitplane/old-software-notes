# reopen.py [pict] NAME...: open each saved file in a freshly started MacDraft and photograph it
from md import *
a=sys.argv[1:]; ext=''
if a[0]=='pict': ext='.pict'; a=a[1:]
if a==['all']: a=sorted(f for f in os.listdir(W+'/xfer') if os.path.exists(f'{W}/xfer/{f}.pict'))
o='re'+ext.strip('.')
for n in a:
    if not clean(): print('cannot clear',n); shot('stuck'); break
    cmd('o',1.6); typ(n+ext,.4); key('Return',2.2); move(625,300,.2)
    for i in range(12):
        if windows(): break
        s(.4)
    s(.6); shot(f'{o}/{n}'); print(n,'opened' if windows() else 'NOT OPENED',flush=True)
