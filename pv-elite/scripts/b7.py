begin()
def st(n,page,fn):
    sh(n); menu('Input',page); time.sleep(.8); fn(); time.sleep(.4); shot('pg-'+n); menu('Input',3); time.sleep(.6); done(n)
def fv(x,y,v): fill(x,y,v); k('Return')
def pick(ax,ay,x,y):
    c(ax,ay); time.sleep(.4); c(x,y); time.sleep(.4)
st('sdpres',1,lambda: fv(260,89,150))
st('sdtemp',1,lambda: fv(260,110,400))
st('smisc',1,lambda: fv(260,320,7))
st('sbox',1,lambda: c(172,383))
st('swind',2,lambda: fv(260,110,95))
st('swcode',2,lambda: pick(270,89,200,122))
def wu():
    pick(270,89,200,154); fv(136,256,10); fv(278,256,21); fv(136,277,30); fv(278,277,34)
st('swuser',2,wu)
st('sscode',2,lambda: pick(601,89,560,123))
