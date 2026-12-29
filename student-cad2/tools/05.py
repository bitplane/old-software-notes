from lib import *
def alt(n):
    do('raw+Alt_L','w:.1')
    for c in str(n): h.raw('KP_'+c,1); time.sleep(.08); h.raw('KP_'+c,0); time.sleep(.08)
    do('raw-Alt_L','w:.2')
def txt(s,size=3,forms=(),angle=0,at_=(2000,1500),codes=()):
    def f():
        text(forms=forms,size=size,angle=angle); tool('text'); do('k:space','w:1.2','k:Escape','t:'+s)
        for n in codes: alt(n); do('k:space')
        shot('typing'); do('k:Return','w:.8'); put0(*at_)
    return f
make('TEXT01',txt('ABC def')); make('TEXT02',txt('ABC def',size=4)); make('TEXT03',txt('ABC def',forms=(1,2,3,4,5,6)))
make('TEXT05',txt('ABC def',forms=(1,3))); make('TEXT09',txt('ABC def',angle=2))
make('TEXT40',txt('123456789A123456789B123456789C123456789D'))
make('UMLAUT',txt('',codes=(132,148,129,142,153,154,158,225,248)))
