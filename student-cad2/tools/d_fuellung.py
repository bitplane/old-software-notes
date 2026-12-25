from cad import *
new('NACHTRAG'); do('i:Z,5','l:243,238','k:Return','w:1.2'); raster(10); tool('fbox')
for n,(c,r) in enumerate(((2,1),(2,4),(4,6))): fill(c,r); put(500+1500*n,500,1500+1500*n,1100); none()
save(); shot('t8')
