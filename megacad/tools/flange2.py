# flange2.py - goes on with the practice piece: mends two mistakes, then dimensions and a note
import sys,os; sys.path.insert(0,os.path.expanduser('~/tmp/megacad-learn/tools')); from mc import *
home(); hand()
tool(L[14]); click(*L[0]); nap(.3)
for i in range(6): click(*px(31,90)); nap(.4)
shot('e0'); rclick(500,300); nap(.6); shot('e1'); home(); lap('extra circles erased')
edit(R[9]); picks((70,133.5)); kb(); xy(70,90); nap(.8); sel(60); key('Return'); nap(.9); sel(5); key('Return'); nap(.9)
for i in range(4): key('Return'); nap(.8)
shot('e2'); home(); lap('ring of holes again'); shot('e3')
hatch((155,105),col=0,row=0); lap('missing hatch')
saveas('FLANGE2.PRT')
dimp('H',(150,140),(160,140),(150,152)); lap('dim 10')
dimp('V',(166,65),(166,115),(180,65)); dimp('V',(160,40),(160,140),(192,40)); lap('dims 50, 100'); shot('e4')
saveas('FLANGE3.PRT')
