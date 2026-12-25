from cad import *
new('MACLOAD'); tool('box'); put(4000,300,5000,900); none(); do('i:M,1','w:1.5','s:g1','k:Escape','t:VENTIL.ZEI','k:Return','w:2'); shot('g2'); drag(500,300,1000,1500); none(); save(); shot('macload')
pick(1500,1800); do('i:M,6','w:1','s:g3','k:Return','w:1'); shot('g4'); none();
all_(); msave('AUFGEL'); shot('g5')
