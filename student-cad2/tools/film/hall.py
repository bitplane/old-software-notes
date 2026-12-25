# hall.py [LAST] - the film's drawing, step by step, from an empty sheet, at hand speed. Writes the time of every step to work/hall.tsv
import cad
from cad import *
LOG=[]; T0=time.time(); S=[T0,None]; LAST=sys.argv[1] if len(sys.argv)>1 else ''
def step(n):
    now=time.time()
    if S[1]:
        LOG.append('%s\t%.1f\t%.1f'%(S[1],S[0]-T0,now-S[0])); open(h.D+'/work/hall.tsv','w').write('\n'.join(LOG)+'\n'); do('s:h_'+S[1])
        if S[1]==LAST: sys.exit()
    S[0]=time.time(); S[1]=n
def view(f,x=0,y=0,e=None):
    cad.U=f*10; cad.X0,cad.Y0=x,y; cad.EMPTY=e or ((606,143) if f==3 else (600,340))
FP={3:(341,222),1:(243,238),.6:(243,206)}
def factor(f): do('i:Z,5','l:%d,%d'%FP[f],'k:Return','w:1.2'); view(f)
def page(): do('i:Z,2','w:1.2')
def place(x,y,dx,dy): 'take the copy at x,y, by itself, and move it'; none(); pick(x,y); drag(x,y,dx,dy)
def group(name,first,*more):
    none(); pick(*first)
    for m in more: add(*m)
    do('w:.3'); macro(name)
def fboxes(*a):
    for b in a: put(*b); none()

A,B=3300,1800      # the inner corner of the hall. 1000 units are a metre; the grid is 15 cm, and 3 cm for the chairs
def I(*v): return tuple(q+(A,B)[k%2] for k,q in enumerate(v))
def hall(*a): fboxes(*(I(*b) for b in a))
c=lambda x,y,X,Y: put(*I(x,y),*I(X,Y))

step('open'); hand(); do('k:Control_L+n','w:1.4','k:Escape','t:HALL.ZEI','k:Return','w:1.8'); factor(1)
step('grid'); raster(15)
step('stools'); tool('circle'); C=1650
for dx,dy in ((0,-1050),(750,-750),(1050,0),(750,750),(0,1050),(-750,750),(-1050,0),(-750,-750)): put(C+dx,C+dy,C+dx+150,C+dy)
none()
step('round table'); tool('fcircle'); fill(1,5); put(C,C,C+750,C); none()
step('round macro'); all_(); macro('ROUND'); none()
step('zoom out'); factor(3)
step('to its place'); pick(C,C); drag(C,C,5850,1650); none()
step('two more'); pick(7500,3300); copy(); place(9000,4800,1650,-1500); copy(); place(12150,4800,1650,-1500); none()
step('second row'); group('THREE',(7500,3300),(10650,3300),(13800,3300)); copy(); place(9000,4800,-1500,1650); none()
step('walls'); tool('fbox'); fill(2,2)
hall((0,-150,6750,0),(7650,-150,13650,0),(13500,0,13650,5100),(13500,6000,13650,6150),(0,6150,2700,6300),(4500,6150,9000,6300),(10800,6150,13650,6300))
step('kitchen'); hall((-3000,-150,0,0),(-3000,0,-2850,6150),(-3000,6150,0,6300),(-150,0,0,1800),(-150,4200,0,5100),(-150,6000,0,6150))
tool('box'); hall((-150,1800,0,4200),(-2850,0,-2250,6150))
tool('round'); hall((-2700,1050,-2400,1800)); tool('circle')
for y in (3450,3900): put(*I(-2550,y),*I(-2400,y))
none()
step('food'); tool('fbox'); fill(4,4); hall((0,1800,750,4200)); text(size=3); write('FOOD',*I(960,3120)); none(); write('KITCHEN',*I(-2070,3120)); none()
step('doors'); tool('line'); hall((6750,-150,6750,-1050),(13650,6000,14550,6000)); tool('arc'); hall((6750,-150,7650,-150),(13650,6000,14550,6000))
write('SIDE DOOR',*I(7800,-330)); none(); write('DOOR',*I(13800,4900)); none()
step('count'); text(size=4); write('6 x 8 = 48',*I(0,6990)); none()
step('save rounds'); save(); do('w:.5')
step('delete'); pick(7500,3300); add(7500,6450); do('w:.4','i:E,6','w:.9','s:h_ask','k:Return','w:1'); none(); do('k:Control_L+x','w:1.2'); factor(3)
step('go close'); factor(.6); page(); do('i:Z,1','w:.9','c:148,129','w:1.5'); view(.6,5880,2760)
step('fine grid'); raster(3)
step('one chair'); tool('fbox'); fill(2,2); c(2940,1080,3360,1140); none(); tool('box'); c(2940,1140,3360,1500); none()
group('CHAIR',I(3150,1110),I(3150,1350))
step('two'); copy(); place(*I(3510,1650),300,-300); add(*I(3150,1350)); macro('TWO')
step('four'); copy(); place(*I(4110,1710),900,-300); add(*I(3150,1350)); macro('FOUR')
step('eight'); copy(); none(); pick(*I(5310,1650)); do('w:.5'); mirh(); do('w:.5'); drag(*I(5310,1650),-300,870); none()
step('table'); tool('fbox'); fill(1,5); c(2850,1500,5250,2250); none(); group('EIGHT',I(4950,1350),I(4950,2400),I(3990,1800)); none()
step('zoom out 2'); raster(15); factor(3); page(); do('i:Z,1','w:.9','c:1,60','w:1.5')
step('sixteen'); pick(*I(3990,1800)); copy(); place(*I(5700,3300),900,-1500); add(*I(3990,1800)); macro('SIXTEEN')
step('thirty-two'); copy(); place(*I(8400,3300),3300,-1500); add(*I(3990,1800)); macro('ROW')
step('sixty-four'); copy(); place(*I(12900,3300),-1500,900); none()
step('new count'); pick(*I(510,6930)); do('k:Control_L+w','w:1','k:Escape','t:8 x 8 = 64','k:Return','w:.8'); none()
step('clear way'); border(); tool('fbox'); fill(3,3); hall((0,0,13500,900),(12600,900,13500,6150),(0,5250,12600,6150)); border()
step('windows'); tool('box'); hall((2700,6150,4500,6300),(9000,6150,10800,6300))
step('title'); write('SUPPER FOR 60',*I(-3000,-450)); none()
step('scale bar'); tool('fbox'); fill(2,2); hall((7500,6600,9000,6900),(10500,6600,12000,6900)); tool('box'); hall((9000,6600,10500,6900),(12000,6600,13500,6900)); text(size=3); write('6 m',*I(13680,6930)); none()
step('clean'); do('k:Control_L+x','w:1.2'); factor(3); none()
step('save'); save(); do('w:.5')
step('end'); step('done')
