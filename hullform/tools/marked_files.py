# writes version 6 files with marked numbers, to see where the demo shows them
import sys
def hull(name,h7=0,h8=0,h9=2,first=0,second=0,bow=None,stern=None,ends=None,tail='0\n3 0 0 0',lines=None):
    xs=[0,1,2,3,4]; b=[0,.5,.7,.65,.5]
    S=[(x,[(y,-.5,0,0),(y*.7,0,0,1),(0,.1,0,1)]) for x,y in zip(xs,b)]
    n=3; z=[(0,0,0,0)]*n
    S+= [(first,bow or z),(second,stern or z)]
    o=['  200.000     2.100     0.250   1   3   3  %.3f  %.3f %d'%(h7,h8,h9)]
    for x,L in S: o.append('%9.4f'%x+' '.join('%8.4f'%v for r in L for v in r))
    if h9>1: o+=['line ends']+[' %d %d'%e for e in (ends or [(0,4)]*n)]+tail.split('\n')
    open(name+'.HUD','w',newline='').write('\r\n'.join(o)+'\r\n')
hull('E0'); hull('E1',2.5,30,first=.111,second=.222)
hull('E2',bow=[(.1,.2,.3,.4),(.5,.6,.7,.8),(.9,1.1,1.2,1.3)],stern=[(1.4,1.5,1.6,1.7),(1.8,1.9,2.1,2.2),(2.3,2.4,2.5,2.6)])
hull('E3',ends=[(0,4),(1,3),(0,4)],tail='0\n3 1 2 3')
hull('E4',h9=1)
def patch(src,dst,f):
    t=open(src+'.HUD',newline='').read().split('\r\n'); f(t); open(dst+'.HUD','w',newline='').write('\r\n'.join(t))
def g(t): t[0]=t[0].replace('0.000 2','0.000 2   1.750')
patch('E0','E5',g)
def g(t): t[0]=t[0].replace('0.000 2','0.000 5   1.750')
patch('E0','E6',g)
b=open('../x709/BIGTANK.HUD',newline='').read(); open('BT.HUD','w',newline='').write(b)
b2=b.replace('3 1 2 100.0000 1.0000','3 2 1 60.0000 0.8000'); open('BT2.HUD','w',newline='').write(b2)
b3=b.replace('3 1 2 100.0000 1.0000','3 1 1 60.0000 0.8000').replace('   0.000 5 0','   0.000 2'); open('BT3.HUD','w',newline='').write(b3)
