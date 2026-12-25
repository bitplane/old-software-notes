from cad import *
# rezoom NAME - open a drawing in a fresh program and take it in the normal view and zoomed in once and twice
n=sys.argv[1]; menu('F',1,1.5); do('t:'+n.upper()+'.ZNG','k:Return','w:3'); settle(); menu('A',7,1); bar('B1',1); settle(1)
for z in range(3):
    if z: menu("B",1,1.5); settle(6,90)
    do('m:636,376','w:.5'); settle(.5); shot('re_%s_z%d'%(n,z))
menu("B",3,1.5); settle(6,90); do('m:636,376','w:.5'); settle(.5); shot('re_%s_z3'%n)
