import cad
from cad import *
new('RAND')
do('k:Control_L+x','w:1.5'); cad.U=40; tool('box'); put(400,400,24400,12400); none()
cad.U=10; do('i:Z,5','c:243,238','k:Return','w:.8')
do('g:100,387,618,387','w:1','g:628,85,628,380','w:1','g:628,300,628,380','w:1')
do('m:20,80','w:.4','m:21,81','w:1.2'); shot('n0'); do('m:20,80','w:.4','m:21,81','w:1.2','s:n1','m:612,370','w:.4','m:614,374','w:1.2','s:n2')
tool('line'); draw(); do('g:300,200,600,350','w:.2','d:600,350','w:.5'); none(); save(); do('k:Control_L+x','w:1.5'); shot('rand')
