# after a restart, opens each plot variant in CC-PLOT: screen view (left), and the scale, text height and plot size it came up with
from d import *
fresh('plot')
for n in sys.argv[1:]:
    s.esc(3); s.open(n)
    if n+'.CCC' not in '\n'.join(lines()[:3]): raise Problem('wrong file '+n)
    s.menu('p','View plot'); time.sleep(.5); s.key('Home'); s.quiet(.4); hand.grab(640,480).save(f'{D}/shots/v-{n}.png'); s.key('Escape'); s.quiet(.3); s.esc(2)
    got=[]
    for it in ('Scale','Text height'):
        s.menu('p',it); time.sleep(.4); got.append([l.strip('~ ') for l in lines() if 'Scale' in l or 'Height' in l][-1:]); s.esc(3)
    print('ok',n,got,flush=True)
