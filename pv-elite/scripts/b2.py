begin()
def one(n,act_=None,**kw):
    sh(n,**kw)
    if act_: act_()
    done(n)
one('shti',act_=lambda: f(ti=400))
one('shpe',act_=lambda: f(pe=15))
one('shte',act_=lambda: f(te=-20))
one('shnode',act_=lambda: (f(to=120),f(fr=110)))
one('shbig',dia=600,length=200,thick=6)
one('shsmall',dia=6.625,length=0.25,thick=0.0625)
one('shfrac',dia=35.4375,length=5.123456,thick=0.28125)
# look at the material picker
sh('shmat'); d('mat'); time.sleep(1); shot('mat1')
