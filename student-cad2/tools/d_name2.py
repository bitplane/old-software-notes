from cad import *
for n in ('ABC','ABCD'):
    hand(); do('k:Control_L+n','w:1.2','c:250,294','w:1.5','c:290,124','k:Escape','t:'+n+'.ZEI','w:.3'); do('s:p_'+n,'k:Return','w:1.5','i:Z,5','c:243,238','k:Return','w:.8')
    tool('line'); put(500,500,1500,700); save(); shot('q_'+n); do('k:Return','w:.8'); none(); close(); do('k:Return','w:.8')
