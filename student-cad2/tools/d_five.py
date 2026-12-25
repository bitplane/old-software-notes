from cad import *
for n in ('AB','CD','EF','GH'): hand(); do('k:Control_L+n','w:1.2','k:Escape','t:'+n+'.ZEI','k:Return','w:1.5')
shot('v1'); do('i:X,8','w:1'); shot('v2'); do('k:Control_L+n','w:2'); shot('v3'); do('k:Escape','t:IJ.ZEI','k:Return','w:2'); shot('v4')
