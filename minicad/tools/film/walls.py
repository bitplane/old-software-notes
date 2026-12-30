from drv import *
key('Escape');c(52,122);key('ctrl+a');key('Delete',settle=1);c(52,342)
for p in (417,235),(417,145),(273,145): c(*p)
mv(273,235);time.sleep(1);dc(273,235,settle=2);key('x')
