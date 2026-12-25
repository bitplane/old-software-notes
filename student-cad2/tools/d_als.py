from cad import *
new('ALSA'); tool('line'); put(500,500,1500,700); none()
for n in ('ALSB','ALSCD','ALSDEF'): do('i:D,4','w:1.5','k:Escape','t:'+n+'.ZEI','s:w0_'+n,'k:Return','w:2.5'); shot('w_'+n); do('k:Return','w:.8'); none()
