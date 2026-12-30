from rec import *; import scenes,sys
r=Rec('/tmp/x',True); S=W0+'/../shots/'
o=r.typ; k=[0]
def shot(n): xd.save(S+n+'.png')
for n in sys.argv[1:]:
    getattr(scenes,n)(r); shot(n)
