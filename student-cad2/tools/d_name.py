from cad import *
for n in ('A','ABC','ABCD','ABCDE','ABCDEFG','ABCDEFGH','LISTE'):
    new(n); tool('line'); put(500,500,1500,700); do('w:.3'); save(); shot('n_'+n); do('k:Return','w:.8'); none(); close(); do('k:Return','w:.8')
