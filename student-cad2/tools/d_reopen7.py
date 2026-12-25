from reo import *
load('RAND',0); load('LINIEN')
def prn(n): do('i:X,1','w:1','c:221,175','w:.2','k:Return','w:2','c:247,267','w:70'); shot('pr_'+n)
prn('linien'); at(5990,3000); do('w:1'); load('GARTEN'); prn('garten')
