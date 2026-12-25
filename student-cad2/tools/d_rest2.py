from cad import *
hand(); do('k:Control_L+n','w:1.4','k:Escape','t:GARTEN.ZEI','k:Return','w:2.5'); none(); shot('z0')
do('i:Z,1','w:1','m:30,70','w:.5','s:z1','down','w:.7','m:60,90','w:.3','m:110,120','w:.6','s:z2','up','w:1.5'); shot('z3')
do('c:60,100','w:1.2'); shot('z4'); do('i:Z,3','w:1.2'); shot('z5')
do('k:Control_L+z','w:1','m:30,70','w:.5','down','w:.7','m:60,90','w:.3','m:110,120','w:.6','up','w:1.5'); shot('z6'); do('k:Control_L+x','w:1.2')
do('raw+Alt_L','w:.3','m:500,300','w:.2','down','w:.15','up','w:.3','raw-Alt_L','w:1.4'); shot('z7')
