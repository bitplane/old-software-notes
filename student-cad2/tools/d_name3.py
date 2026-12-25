# does a file box between opening and saving change the save error?
from cad import *
for n,how in (('ABC','cancel'),('ABCD','cancel'),('ABCDE','load'),('ABCDEF','load')):
    new(n); tool('line'); put(500,500,1500,700); none(); do('i:M,1','w:1.5')
    if how=='load': do('k:Escape','t:VENTIL.ZEI','k:Return','w:2')
    else: do('s:o_'+n+'0','l:328,361','w:1')
    none(); save(); shot('o_'+n); do('k:Return','w:.8'); none(); close(); do('k:Return','w:.8')
