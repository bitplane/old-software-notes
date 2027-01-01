begin()
def st(n,fn):
    sh(n); menu('Input',0); time.sleep(.8); fn(); time.sleep(.5); shot('pg-'+n); menu('Input',3); time.sleep(.6); done(n)
def line(y,t): at(339,y); time.sleep(.4); typ(t)
def alt(code):
    raw('Alt_L',1); time.sleep(.1)
    for d_ in str(code): key('KP_'+d_); time.sleep(.08)
    raw('Alt_L',0); time.sleep(.2)
st('hd1',lambda: line(118,'FIRST LINE'))
st('hdlong',lambda: (line(118,'A234567890'*6+'ABCD'), line(139,'B234567890'*6+'ABCD'), line(160,'C234567890'*6+'ABCDEFGH')))
st('ttl1',lambda: (at(300,320), time.sleep(.4), typ('ONE TITLE LINE')))
def acc():
    at(339,118); time.sleep(.4); typ('ACCENTS ')
    for n_ in (130,129,164,248,171): alt(n_); typ(' ')
st('ttlacc',acc)
def many_():
    at(300,320); time.sleep(.4)
    for i in range(1,31): typ('TITLE LINE %02d'%i); k('Return') 
st('ttlbig',many_)
