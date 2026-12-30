"""The take: every step of the film, done in the running program. take.py start | open FILE | SECTION..."""
import sys
from rec import *
CX,CY=670,387; U=6.0            # front view of the object and figure editors
CS=376                          # height of the zero line in the sequence editor (the time ruler takes some room)
BX,BU=708,5.72                  # with the material bar open
px=lambda x:CX+x*U
py=lambda y:CY-y*U
sy=lambda y:CS-y*U
bx=lambda x:BX+x*BU
by=lambda y:CY-y*BU
RX=lambda f:157+8*f             # time ruler, 8 px a frame
RY=692
ROW1,ROW2=(95,95),(95,108)      # rows in the selector lists
def dz(r,w=560): r.zoom(280,157,w)     # look at a dialog, top left
def cube(r,x,y,w,h,size,loc,mid=None,X=px,Y=py):
    r.click(48,388); r.drag(X(x),Y(y),X(x+w/2),Y(y+h/2)); r.dbl(X(x)+3,Y(y)+3); r.dlg(); dz(r)
    if mid: r.sync(mid)
    r.fields(1002,*size); r.fields(1007,*loc)
def A(r):
    r.cue('02'); r.still(); r.full(); r.move(760,300); r.sync('They spell'); r.move(60,13); r.sync("It's made"); r.click(82,37); r.zoom(320,180,640); r.move(110,75); r.sync('but it'); r.move(110,100); r.wait(1); r.key('Escape'); r.full(); r.move(600,420)
    r.cue('03'); r.zoom(670,290,800); r.move(px(0),py(0)); r.move(px(0),py(31)); r.sync('The carrier'); r.move(px(-9.5),py(34)); r.move(px(9.5),py(34)); r.sync('With the flag up'); r.move(px(0),py(36)); r.move(px(0),py(45)); r.sync('over the roof'); r.move(px(-9.5),py(39)); r.move(px(9.5),py(39)); r.sync('With the flag down'); r.move(px(0),py(34)); r.move(px(9),py(34)); r.sync('past the end'); r.move(px(9.5),py(41)); r.move(px(9.5),py(29)); r.sync("I'll call"); r.move(px(0),py(0)); r.move(px(10),py(0)); r.full()
    r.cue('04'); r.sync('I take'); r.click(48,388); r.drag(px(0),py(15),px(3),py(28)); r.sync('Then I double'); r.dbl(px(1),py(18)); r.dlg(); dz(r); r.sync('Four by'); r.fields(1002,'4','30','4'); r.sync('The location'); r.fields(1007,'0','15','0'); r.press(1); r.zoom(640,320,1000)
    r.cue('05'); r.full(); cube(r,0,32,18,4,('17','1','5.5'),('0','30.5','0'),'Seventeen'); r.press(1); r.zoom(640,320,1000)
    r.cue('06'); r.full(); cube(r,0,36,20,8,('19','5','6.5'),('0','33.5','0'),'Nineteen'); r.press(1); r.zoom(640,320,1000)
    r.cue('07'); r.zoom(480,300,960); r.sync('cylinder'); r.click(18,418); r.zoom(670,220,640); r.sync('The way'); r.drag(px(-10),py(39),px(10),py(39)); r.dbl(px(-6),py(40)); r.dlg(); dz(r); r.sync('Six and'); r.fields(1004,'6.5','6.5','24','1','19'); r.fields(1001,'-9.5','36','0'); r.press(1); r.zoom(670,200,600); r.move(px(12),py(38))
def B(r):
    r.cue('08'); r.full(); r.move(px(4),py(12)); r.sync('This button'); r.click(166,61); r.zoom(400,225,800); r.sync('I double'); r.dbl(100,153); r.dlg(); r.zoom(320,222,640); r.fields(1000,'wood'); r.sync('the diffuse'); r.click(*r.c[1102]); r.sync('A hundred and fifty'); r.fields(1008,'150','100','55',end=True); r.wait(1); r.press(1); r.full()
    r.cue('09'); r.sync('I pick'); r.click(BX,by(12)); r.sync('take the'); r.click(bx(6),by(30.5),3); r.sync('Click the'); r.zoom(480,270,960); r.click(100,153); r.sync('then Apply'); r.click(103,103); r.full(); r.click(BX+200,by(-20)); r.sync('If you'); r.menu('View','Perspective'); r.zoom(700,330,960); r.wait(2.0); r.full(); r.menu('View','Front')
def C(r):
    r.cue('10'); r.sync('so it gets'); r.menu('Object','New'); r.sync('I draw'); cube(r,0,3,3,6,('0.75','6','0.25'),('0','3','3.5'),'The arm',bx,by); r.wait(.8); r.press(1); r.zoom(700,350,500)
    r.cue('11'); r.full(); cube(r,5,6,6,4,('3','2.5','0.25'),('1.5','4.75','3.5'),'three by',bx,by); r.press(1); r.zoom(480,270,960); r.sync('Red'); r.dbl(100,153); r.dlg(); r.zoom(320,222,640); r.fields(1000,'red'); r.click(*r.c[1102]); r.fields(1008,'200','20','20',end=True); r.press(1); r.zoom(480,270,960); r.menu('Edit','Select All'); r.click(100,153); r.click(103,103); r.click(166,61); r.click(px(20),py(-20)); r.zoom(670,360,460); r.wait(.8)
def F(r):
    r.cue('12'); r.full(); r.sync('Mode'); r.menu('Mode','Figure'); r.kind='figure'; r.zoom(670,380,700); r.sync('I click'); r.click(CX,CY+13); r.full(); r.menu('Build','Insert Bone'); r.dlg(); dz(r); r.sync('thirty'); r.fields(1002,'34.5'); r.press(1); r.zoom(640,320,900); r.sync('The top'); r.move(px(4),py(34.5))
    r.cue('13'); r.click(CX,py(12)); r.full(); r.menu('Build','Insert Bone'); r.dlg(); dz(r); r.fields(1002,'6'); r.press(1); r.zoom(640,230,820)
    r.cue('14'); r.full(); r.sync('The long'); r.menu('Build','Add Object'); r.dlg(); dz(r); r.click(*ROW1); r.press(1); r.zoom(640,230,820); r.sync('The short'); r.click(CX,py(36.2)); r.full(); r.menu('Build','Add Object'); r.dlg(); dz(r); r.click(*ROW2); r.press(1); r.zoom(640,230,820); r.wait(.8)
    r.cue('15'); r.sync('I double'); r.dbl(CX,py(36.2)); r.dlg(); r.zoom(320,180,640); r.sync('free it'); r.click(*r.c[1033]); r.fields(1006,'0','0','90'); r.sync('Those are'); r.wait(1.5); r.press(1); r.full()
def G(r):
    r.kind='figure'
    r.cue('16'); r.sync('Mode'); r.menu('Mode','Sequence'); r.kind='sequence'; r.menu('Settings','Sequence'); r.dlg(); dz(r); r.press(1088); time.sleep(.5); r.dlg(); r.click(*ROW1); r.press(1); time.sleep(.5); r.dlg(); r.sync('give it'); r.fields(1002,'48'); r.wait(.6); r.press(1); r.full()
    r.cue('17'); r.zoom(480,450,960); r.click(18,381); r.sync('At the'); r.click(RX(0),RY); r.zoom(480,270,960); r.click(CX,sy(35.5)); r.click(48,187); r.zoom(670,190,560); r.sync('I pull'); r.drag(CX,sy(40),px(-9),sy(33),n=16); r.wait(1)
    r.cue('18'); r.zoom(480,450,960); r.click(RX(24),RY); r.zoom(670,190,560); r.sync('swing'); r.drag(px(-6),sy(34.5),px(1),sy(42),n=16); r.wait(1); r.full()
def anim(r,frames):
    fs=[]
    for f in frames: move(RX(f),RY); xd('mousedown',1); time.sleep(.05); xd('mouseup',1); time.sleep(.25); n=r.n; r.still(quick=True); fs.append(r.ev.pop()['f'] if r.n>n else fs[-1])
    r.ev.append(dict(e='anim',f=fs))
def H(r):
    r.kind='sequence'
    r.cue('19'); r.click(RX(1),RY); r.click(RX(0),RY); r.zoom(560,315,1120); r.click(17,255); time.sleep(3); r.click(49,255); r.last=None; anim(r,range(48)); r.wait(.6); r.full()
    r.cue('20'); r.click(48,308); r.sync('View'); r.menu('View','Back'); r.zoom(670,190,560); r.sync('look at'); r.move(px(8),sy(41)); r.wait(1.5)
def I(r):
    r.kind='sequence'
    r.cue('21'); r.full(); r.menu('Mode','Object'); r.kind='object'; r.zoom(480,270,960); r.sync('make the'); r.dbl(CX,py(1.5)); r.dlg(); dz(r); r.sel(1004); r.type('9'); r.sel(1008); r.type('4.5'); r.press(1); r.zoom(480,270,960); r.sync('Then the'); r.dbl(px(2),py(4.75)); r.dlg(); dz(r); r.sel(1008); r.type('7.75'); r.press(1); r.zoom(670,340,520); r.wait(1)
    r.cue('22'); r.full(); r.menu('Mode','Sequence'); r.kind='sequence'; r.zoom(670,190,560); r.sync('Now the'); r.move(px(8),sy(43)); r.move(px(7),sy(40.2)); r.wait(1); r.full()
    r.cue('23'); r.menu('View','Front'); r.click(RX(0),RY); r.zoom(670,190,560); r.sync('nine'); r.move(px(-9.6),sy(37)); r.wait(1.5)
def K(r):
    r.kind='sequence'
    r.cue('24'); r.full(); r.sync('Mode'); r.menu('Mode','Scene'); r.kind='scene'; r.sync('I add'); r.menu('Build','Add Figure'); r.dlg(); dz(r); r.click(*ROW1); r.press(1); r.full(); r.sync('then I add'); r.menu('Build','Add Sequence'); r.dlg(); dz(r); r.click(*ROW1); r.press(1); r.full(); r.sync('The camera'); r.dbl(913,210); r.dlg(); r.zoom(320,180,640); r.sync('so I'); r.fields(1001,'42','45','56'); r.press(1); r.full(); r.menu('View','Camera'); r.wait(1.5)
def L(r):   # unfinished: the sky colour
    r.kind='scene'
    r.cue('24b'); r.menu('Settings','Environment'); r.dlg(); r.zoom(320,180,640); r.press(1088); time.sleep(.8); r.still(); r.dlg(); print(r.txt)
def M(r):   # the rest of 24b, then Save As
    r.kind='scene'; r.dlg(); r.fields(1008,'150','190','235',end=True); r.press(1); time.sleep(.6); r.dlg(); r.press(1); r.full(); r.wait(.6)
    r.cue('25'); r.sync('Save it'); r.menu('File','Save As'); r.dlg(); print(r.txt)
def N_(r): pass
def P(r):   # continuation of 25
    r.kind='scene'; r.dlg(); r.type('mailbox'); r.wait(.5); r.press(1); time.sleep(1); r.still(); r.sync('Then Render'); r.menu('Render','Render to File'); r.dlg(); print(r.txt)
def Q(r):   # continuation of 25: the movie dialog, then the rendering
    import glob
    r.kind='scene'; r.dlg(); dz(r,620); r.fields(1002,'mailbox'); r.press(1064); r.sel(1005); r.type('90'); r.sel(1000); r.type('1920'); r.key('Tab'); xd('key','End'); xd('key','shift+Home'); r.type('1080'); r.press(1031); r.wait(.5)
    r.press(1); r.full()
    d=W+'/wp/drive_c/Anim8or/'
    for i in range(120):
        time.sleep(.7); n=r.n; r.still(settle=False,quick=True)
        if r.n>n: r.wait(.25)
        k=len(glob.glob(d+'mailbox*.jpg'))
        if k>=48: break
    print('frames',k); time.sleep(1); r.still()
if __name__=='__main__':
    up()
    if sys.argv[1]=='start': restart(); redraw()
    elif sys.argv[1]=='open': restart(); redraw(); openf(sys.argv[2])
    else:
        for s in sys.argv[1:]:
            r=Rec(s); globals()[s](r); r.save()
