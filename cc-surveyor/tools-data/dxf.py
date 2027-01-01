# dxf.py - exports every survey as DXF from CC-PLOT: "by object", 4 decimals; and extra ones of EVERY
from d import *
S=D+'/c/S/'
def export(name,how='Object',dec=4,out=None):
    out=out or name
    if os.path.exists(S+out+'.DXF'): return
    s.esc(3); s.menu('f','Save dxf'); time.sleep(.3); s.pick(how); s.quiet(.3)
    if 'decimals' in '\n'.join(lines()): s.say(dec)
    s.say(out); s.quiet(.6); s.esc(2)
    if not os.path.exists(S+out+'.DXF'): raise Problem('no dxf '+out)
    print('ok',out,flush=True)
fresh('plot')
names=sys.argv[1:]
for n in names:
    s.esc(3); s.open(n)
    if n+'.CCC' not in '\n'.join(lines()[:3]): raise Problem('wrong file '+n)
    export(n)
    if n=='EVERY': export(n,'Layer',4,'EVERYLAY'); export(n,'Object',0,'EVERYD0')
