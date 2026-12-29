import sys,time,os; sys.path.insert(0,'scripts')
from cadm import *
b=Cad(); b.load(os.getcwd()+'/main.vsf'); b.cmd(0xa2,struct.pack('<HH',1,255)); b.setirq(0x73ec); b.wait(.3)
b.save(os.getcwd()+'/main_all.vsf'); b.cmd(0x41,struct.pack('<BBB',1,0,len(os.getcwd()+'/main_nd.vsf'))+(os.getcwd()+'/main_nd.vsf').encode())
def m(): return b.mem(0,0xffff)
b.m1('menu2',after=1); a=[m()]; seq=['left','left','up','up','up','down','right','right','right','down','down','down']
for d in seq: b.push(d,.1,.15); a.append(m())
b.wait(.5); q=m()
import numpy as np
A=np.array([list(x) for x in a]).astype(int)
# column var changes only on l/r by consistent delta; row var on u/d
D=np.diff(A,axis=0)
lr=[i for i,d in enumerate(seq) if d in('left','right')]; ud=[i for i in range(len(seq)) if i not in lr]
for name,ch,no in (('col',lr,ud),('row',ud,lr)):
    ok=np.where((D[no]==0).all(0)&(np.abs(D[ch]).sum(0)>0)&((D[ch]!=0).sum(0)>=len(ch)-2))[0]
    for o in ok[:14]: print(name,hex(o),A[:,o])
b.png('e0')
