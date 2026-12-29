from lib import *
def big(*f):
    def g():
        tool('box'); put(4000,1000,6000,2000)
        for x in f: size(x); shot('big_%d_%s'%(len(f),x))
    return g
make('BIGX00',big()); make('BIGX01',big('4.0'),keepmark=True); make('BIGX02',big('4.0','1.5'),keepmark=True)
