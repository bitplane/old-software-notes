from cad import *
import struct
# reo NAME.EXT - open a file in a fresh program and take a picture of all its layers
f=sys.argv[1]; n,e=f.split('.'); lib=sys.argv[2:]
if e=='ZNG':
    d=open('work/st/c/ZEICHN./'+f,'rb').read(); L=[i for i in range(6) if struct.unpack('>I',d[8+4*i:12+4*i])[0]]
    menu('F',1,1.5); do('t:'+f,'k:Return','w:3'); settle()
elif e=='BID': L=[0]; menu('F',5,1); bar('B1',1.5); settle(); do('t:'+f,'k:Return','w:3'); settle()
for i,s in enumerate(lib or ([f] if e=='SMD' else [])): menu('F',9,1); bar('S%d'%(i+1),1.5); settle(); do('t:'+s,'k:Return','w:3'); settle()
if e=='SMD': menu('A',14,1); settle(); bar('S1',1.5)
else:
    menu('A',7,1)
    for i in L: bar('B%d'%(i+1),1); settle()
do('m:636,376','w:.5'); settle(.5); shot('re_'+n.lower()+'_'+e.lower())
