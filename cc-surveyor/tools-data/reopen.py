# reopen.py NAME... - after a restart, opens each saved survey and takes a picture: the plot (F10) above the list of its points
from d import *
from PIL import Image
fresh()
for name in sys.argv[1:]:
    N=name.upper()
    s.esc(3); s.open(N)
    if N+'.CCC' not in '\n'.join(lines()[:3]): print('WRONG FILE',name,lines()[:3]); break
    C=open(f'{D}/c/S/{N}.CCC',encoding='cp437').read().split('-999')[-1].strip()
    s.key('F10'); s.quiet(.5); s.key('Home'); s.quiet(.4)
    if C: s.key('Next'); s.quiet(.4); s.key('Next'); s.quiet(.4)
    p=hand.grab(640,480).copy(); s.key('Escape'); s.quiet(.3)
    L=[l for l in open(f'{D}/c/S/{N}.CCC',encoding='cp437').read().split('0 0 0')[0].split('\n')[1:] if l.strip()]
    s.menu('e','list Us'); s.say(L[0].split()[0],99); s.quiet(.4)
    t=grab().crop((0,0,720,400)).copy()
    c=Image.new('RGB',(720,480+400)); c.paste(p,(40,0)); c.paste(t,(0,480))
    c.quantize(64,dither=Image.Dither.NONE).save(f'{D}/out/{name}.png'); s.esc(4); print('ok',name,flush=True)
