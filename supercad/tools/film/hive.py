"""hive.py - the beehive box, at hand speed, from an empty drawing. One dot of the normal view is one millimeter of the real box.
Writes the seconds of every step to hive.tsv. PICS=1 takes a picture after each step."""
import os; [os.environ.setdefault(*q) for q in (('SPEED','1'),('HOLD','.08'),('MENU','.45'))]
from cad import *
T=[time.time()]; F=open('hive.tsv','w')
def lap(n):
    settle(); F.write('%s\t%.1f\n'%(n,time.time()-T[0])); F.flush(); print(n,'%.1f'%(time.time()-T[0]),flush=True)
    if os.environ.get('PICS'): shot('h_'+n.replace(' ','_'))
    T[0]=time.time()
XL,XR,YT,YB=39,273,59,307      # inside of the box
def fbox(*a): bar('filled'); rect(*a)
def bin8(): return subprocess.run(['import','-display',h.DISP,'-window','root','-crop','16x14+532+383','+repage','-depth','8','gray:-'],capture_output=True).stdout
def isopen():
    'is the hatch box on the screen? Its left edge is a black bar'
    b=subprocess.run(['import','-display',h.DISP,'-window','root','-crop','1x120+168+140','+repage','-depth','8','gray:-'],capture_output=True).stdout
    return len(b)==120 and max(b)<60
def pattern(c,r):
    'picks a hatch, and looks that the box really opened and closed'
    for i in (0,1):
        settle(); menu('E',3,.3); settle()
        if isopen(): break
        print('hatch box again',c,r,flush=True)
    else: shot('h_failed'); sys.exit('no hatch box')
    for i in (0,1):
        do('c:%d,%d'%(224+70*c,101+24*r),'w:.2'); settle()
        if not isopen(): return
        print('hatch click again',c,r,flush=True)
    shot('h_failed'); sys.exit('hatch box stays open')
GREY=None                      # the delete button while nothing is marked
def sel(*b):
    'marks with a box, looks whether something is marked, and does it once more if not'
    global GREY
    for i in (0,1):
        off(); settle(); GREY=GREY or bin8(); box(*b); settle(.4)
        if bin8()!=GREY: return
        print('marking again',b,flush=True)
    shot('h_failed'); sys.exit('nothing marked: %s'%(b,))
def fit(px,py,x,y,keep=False):
    'a symbol from its page at px,py, picked up and put down with its middle at x,y'
    bar('S1',1.5)
    for i in (0,1,2):
        p=grab(); do('c:%d,%d'%(px,py),'w:.4'); settle()
        if grab()[:640*18]!=p[:640*18]: break     # the head of the symbol page is gone
        print('symbol again',px,py,flush=True)
    else: shot('h_failed'); sys.exit('symbol page stays')
    do('c:%d,%d'%(px,py),'w:.3'); settle(); do('m:%d,%d'%(x,y)); settle(); do('c:%d,%d'%(x,y),'w:.4'); settle()
    if not keep: unmark()
FX,FY,BX,BY=443,183,564,120    # places of the two symbols on their page
Z=lambda x,y:(2*x,2*(y-18)+18)       # the same place zoomed in once
def zin(): menu('B',1,.8); settle(.4)
def zout(): menu('B',3,.8); settle(.4)
def fitz(px,py,x,y): fit(px,py,2*x,2*(y-18)+18)
def twin(gx,gy,dx,first=True):
    """zoomed in, with something marked: copies it and moves the copy dx (millimeters) to the right of the original.
    The copy button puts a copy 7.5 further right and down, 15 dots in this view. gx,gy is a dot on the original"""
    bar('e1',.6); settle(); x,y=gx+15,gy+15; do('m:%d,%d'%(x,y),'w:.2','c:%d,%d'%(x,y),'w:.3'); settle(); x,y=gx+2*dx,gy; do('m:%g,%g'%(x,y)); settle(); do('c:%g,%g'%(x,y),'w:.4'); settle()
def words(l):
    for t,x,y in l: write(t,x,y)

# --- the box
new(); shot('h0'); lap('layer one')
bar('filled'); pattern(2,7); rect(20,YT,XL,YB); rect(XR,YT,292,YB); lap('walls')
off(); do('m:39,200','w:2'); shot('h_pointer_left'); do('m:273,200','w:2'); lap('pointer')
pattern(3,4); rect(5,40,307,YT); rect(20,YB,292,326); pattern(0,8); rect(30,326,60,338); rect(252,326,282,338); lap('lid and floor')
# --- the two symbols, on layer two
edit('B2'); bar('hollow'); rect(430,67,457,299); bar('filled'); pattern(3,0); rect(430,67,457,87); rect(430,289,457,299)
line(3); lok(); seg(443,87,443,289); line(0); lok(); lap('one frame')
off(); sel(420,60,470,306); symbol('FRAME',FX,FY); bar('e8',.6); settle(); lap('frame symbol')
bar('filled'); pattern(0,8); rect(560,100,568,140); off(); sel(550,90,580,150); symbol('BLOCK',BX,BY); bar('e8',.6); settle(); lap('block symbol')
# --- six frames
zin(); fitz(BX,BY,43,130); fitz(FX,FY,60.5,183); lap('first pair')
zout(); sel(35,62,77,305); zin(); twin(122,240,35); lap('second pair')
zout(); unmark(); sel(35,62,112,305); zin(); twin(122,240,70); twin(262,240,70); unmark(); zout(); lap('six frames')
lap('look')
# --- the sums, on layer three
edit('B3'); write('7 x 27 = 189   45 LEFT',360,150); write('45 / 8 = 5.6   TOO NARROW',360,168); lap('seven frames')
write('6 x 27 = 162   72 LEFT',360,204); write('72 / 7 = 10.3  TOO WIDE',360,222); lap('spread out')
write('6 x 27 + 7 x 8 = 218',360,258); write('218 + 16 = 234  A BOARD',360,276); lap('with a board')
# --- the board and the last blocks
edit('B2'); fit(BX,BY,253,130); lap('last block'); edit('B1'); bar('filled'); pattern(2,8); rect(257,YT,XR,YB); lap('board')
edit('B2'); fit(BX,BY,156,63,True); bar('e2',.6); settle(); unmark(); fit(BX,BY,156,303,True); bar('e2',.6); settle(); unmark(); lap('top and bottom')
# --- the sizes
edit('B3'); line(0,1,1); lok(); seg(39,350,273,350); seg(320,59,320,307); line(0,0,0); lok(); write('234',144,371); text((),0,1); tok(); write('248',340,195); text((),0,3); tok(); lap('sizes')
text((0,),2,0); tok(); write('HIVE BOX',360,60); text((0,),4,0); tok(); write('GAPS OF 6 TO 9, IN MM',360,100); lap('title')
bar('hollow'); full('ellipse',566,42,16,7); full('ellipse',550,43,7,11); bar('filled'); pattern(3,1); full('ellipse',574,60,24,10); pattern(0,8); circ(547,59,8); circ(534,61,5)
bar('line'); at((530,57),(523,49)); end(523,49); at((532,56),(528,47)); end(528,47); off(); lap('bee')
# --- the blocks go; first a copy of the drawing that still has them
if os.environ.get('KEEP'): save('HIVEBLK.ZNG'); lap('keep the blocks')      # its file box leaves a scrap on the screen, so not while filming
menu('A',14,1); bar('S1',1.2); settle(); do('c:%d,%d'%(BX,BY),'w:1'); settle(); do('k:Return','w:1'); settle(); do('c:300,360,3','w:1'); settle(); lap('take the block out')
menu('A',9,.8); bar('B2',.8); settle(); lap('hide the frames'); menu('A',7,.8); bar('B2',.8); settle(); lap('show the frames')
menu('A',9,.8); bar('B3',.8); settle(); do('m:560,340'); lap('only wood and gaps'); menu('A',7,.8); bar('B3',.8); settle(); lap('numbers back')
menu('F',2,1.2); do('t:HIVE.ZNG','k:Return','w:2'); lap('save')
menu('A',9,.8); bar('B1',.8); settle(); menu('A',7,.8); bar('B1',.8); settle(); lap('redraw')
do('m:636,376','w:.5'); shot('hive')
