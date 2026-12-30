"""The steps that came out right, one after another (scale, grids, layer height, wall 4", three walls)."""
from drv import *
c(191,31);c(211,51,settle=2);c(279,246);c(717,188,settle=2)          # Page > Scale, 1/4", OK
key('ctrl+8',settle=1.5);dc(408,182);typ("1'");dc(598,182);typ("1'");c(457,453,settle=2)
c(141,31);c(160,51,settle=2);dc(588,303);typ("7'");c(692,193,settle=2)   # Organize > Layers, +-Z
c(52,342);c(215,75,settle=2);typ('4"');c(564,222,settle=2)           # wall tool, settings
for p in (417,235),(417,145),(273,145): c(*p)
mv(273,235);time.sleep(1);dc(273,235,settle=2);key('x');shot('walls')
