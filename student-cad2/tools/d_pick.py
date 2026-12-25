# which shape does a click mark? big box first, small one inside; then the other way round; then an arc
from cad import *
new('PICK'); tool('box'); put(500,500,2500,2000); none(); put(1000,1000,1500,1400); none()
put(3500,1000,4000,1400); none(); put(3000,500,5000,2000); none()
at(1500,1200); do('w:.5'); shot('k1'); at(1500,1200); do('w:.5'); shot('k2'); none()
at(2000,1700); do('w:.5'); shot('k3'); none()
at(4000,1200); do('w:.5'); shot('k4'); none(); at(4600,1700); do('w:.5'); shot('k5'); none()
at(2560,1200); do('w:.5'); shot('k6'); none(); at(2650,1200); do('w:.5'); shot('k7'); none()
