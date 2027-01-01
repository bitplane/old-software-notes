begin()
done_=0
def one(n,act_=None,**kw):
    sh(n,**kw)
    if act_: act_()
    done(n)
sh_=one
one('shh',first=('flip',))
one('shdia',dia=37)
one('shlen',length=7)
one('shthk',thick=0.625)
one('shcorr',act_=lambda: f(corr=0.125))
one('shwind',act_=lambda: f(wind=1.35))
one('sheff',act_=lambda: f(le=0.85,ce=0.7))
one('shpi',act_=lambda: f(pi=150))
