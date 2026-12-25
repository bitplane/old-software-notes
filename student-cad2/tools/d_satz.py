from cad import *
new('SATZ'); tool('box'); put(500,500,900,700); none(); line(1,1,3,1); tool('line'); put(2000,500,2400,700); none(); line(1,1,3,3)
tool('ellipse'); put(1500,700,1800,850); none(); angles(20,70); tool('earc'); put(600,1100,1000,1300); none(); tool('pie'); put(1600,1400,1900,1400); none()
tool('round'); put(2200,1000,2800,1200); none(); text(size=3); write('Tor',2200,1500); none()
all_(); macro('SATZ'); save(); shot('satz')
turn(); msave('SATZL'); shot('satzl'); turn(); turn(); msave('SATZR'); turn(); msave('SATZRUND'); shot('s1')
mirh(); msave('SATZH'); shot('satzh'); mirh(); mirv(); msave('SATZV'); shot('satzv'); mirv(); size('1.5'); msave('SATZ15'); shot('satz15')
