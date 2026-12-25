from cad import *
new('EDIT'); tool('line'); 
for x in (500,1000,1500,2000): put(x,500,x+300,1300); none()
tool('box'); put(3000,500,3600,1000); none()
pick(1100,770); do('k:Control_L+d','w:1','s:g1','k:Return','w:.8'); shot('g2')
pick(3300,500); shot('g3'); drag(3300,500,1000,700); shot('g4'); none()
write('Alt',500,2000); do('k:Control_L+w','w:1','s:g5','k:Escape','t:Neu','k:Return','w:.8'); shot('g6'); none()
save(); shot('edit')
