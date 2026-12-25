# practice piece: the wiring of a garden shed, 1:100, with symbols of our own as macros. Prints the time of every step.
# The symbols come first: a click marks the oldest shape whose box is under it, so walls and door would be in the way
from cad import *
T0=time.time(); ALL=T0
def t(n):
    global T0
    print('%-28s %5.1f'%(n,time.time()-T0),flush=True); T0=time.time()
new('GARTEN'); t('new, raster')
line(1,1,3,3); tool('circle'); put(1500,1700,1700,1700); none(); tool('line'); put(1400,1600,1600,1800); none(); put(1400,1800,1600,1600); none(); t('lamp')
all_(); macro('LAMPE'); none(); t('lamp to a macro')
copy_from=(1650,1850); pick(*copy_from); copy(); none(); pick(2150,2350); drag(2150,2350,2300,-1000); none(); t('copy and move the lamp')
tool('circle'); put(3600,2600,3700,2600); none(); tool('line'); put(3600,2500,3700,2200); none(); pick(3520,2650); add(3650,2300); shot('l1'); macro('SCHALTER'); none(); t('switch')
angles(0,180); tool('arc'); put(1000,2800,1200,2800); none(); tool('box'); put(900,2500,1100,2600); none(); pick(850,2650); add(1000,2550); shot('l2'); macro('DOSE'); none(); t('socket')
pick(1000,2550); copy(); none(); pick(1500,3050); drag(1500,3050,800,-500); none(); shot('l3'); t('second socket')
tool('fbox'); fill(1,5)
for a in ((300,300,5700,400),(300,400,400,2800),(5600,400,5700,2800),(300,2800,3900,2900),(4800,2800,5700,2900)): put(*a); none()
t('five walls, hatched')
fill(2,2); put(5200,500,5500,900); none(); text(size=1); write('Sicherung',4600,650); none(); t('fuse box')
tool('box'); put(600,500,2600,1000); none(); text(size=2); write('Werkbank',1100,850); none(); t('bench')
line(5,1,3,3); tool('line')
for a in ((5200,800,4500,1100),(4100,1300,1700,1700),(3700,2200,4100,1400),(1000,2500,1300,1800),(2300,2500,1700,1800)): put(*a); none()
t('five wires')
line(1,1,1,1); put(300,200,5700,200); none(); line(1,1,3,3); text(size=2); write('5.4 m',2700,150); none(); text(size=4); write('Laube',300,3100); none(); t('size and title')
angles(0,90); tool('arc'); put(3900,2800,4800,2800); none(); tool('line'); put(3900,2800,3900,1900); none(); t('door')
save(); t('save'); print('all %.0f'%(time.time()-ALL)); shot('garten')
