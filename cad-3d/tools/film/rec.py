# rec.py - records the film's steps into rec/PARTn.mkv, with the time of every mark in rec/PARTn.json. Part 1 black and white, part 2 color
import cad,json,subprocess,os
S=8; R=os.path.expanduser('~/tmp/cad-3d-film/rec/'); os.makedirs(R,exist_ok=True); EV=[]
cad.CY=219; idle(make=True); home(); idle()
P=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','x11grab','-framerate','30','-video_size','640x400','-draw_mouse','0','-i',DISP+'+0,0','-c:v','libx264','-preset','ultrafast','-qp','0','-pix_fmt','yuv444p',R+f'part{PART}.mkv'],stdin=subprocess.PIPE); T0=time.time()
def mark(i): EV.append((i,round(time.time()-T0,2))); print(f'{time.time()-T0:6.1f} {i}',flush=True); json.dump(EV,open(R+f'part{PART}.json','w'))
def at(*p): return [(x*S,y*S) for x,y in p]
def draw(p,w=.75): cad.pts(*p,w=w)
def opt(m,row,dwell=.8):
    x=dict(Options=105,Edit=160)[m]; move(x,60); move(x,10); time.sleep(.7); move(x+20,28+16*row); time.sleep(dwell); press(); time.sleep(.7)
def fmenu(m,item,dwell=.7,wait=True):
    x=MENU[m]; move(x,60); move(x,10); time.sleep(.6); move(x+12,28+16*ROWS[m].index(item)); time.sleep(dwell); press(); time.sleep(.5)
    if wait: idle()
CAM=[0,0,0]
def cam(h,v,z=0):
    d=[a-b for a,b in zip((h,v,z),CAM)]; CAM[:]=[h,v,z]; view(h=d[0],v=d[1],zoom=d[2])
def sv(n):
    fmenu('Views','Super',wait=False); a=b''; time.sleep(2)
    for i in range(60):
        time.sleep(1.2); b=grab(0,0,640,400)
        if a==b and len(set(b))>1: break
        a=b
    mark(n); shot('film-'+n); time.sleep(1.5); mark(n+'-'); press(); time.sleep(1.5); home(); move(4,60); idle()
def mode(m): menu('Modes',m)
def names(n,**k): name(n,**k)
def pick(*i):
    menu('Objects','Select'); click(364,261); time.sleep(.3)
    for k in i: click(slot(k)[0],slot(k)[1]+16,.6)
    time.sleep(.6); key('Return'); time.sleep(.6); idle()
def cut(a,b,n,t):
    mark(t); fmenu('Join','Join'); time.sleep(.5); mark(t+' box'); click(*slot(a),.9); click(*slot(b),.9); click(284,273,.8); typ(n); time.sleep(.6); mark(t+' go'); key('Return'); time.sleep(1.5); w=joinwait(); mark(t+' done'); time.sleep(1); print('cut',w)
time.sleep(1.5); mark('start')
if PART==1:
    x=MENU['Generate']; time.sleep(1); mark('b1'); move(x,60); move(x,10); time.sleep(.8); move(x+12,28+16); mark('extrude'); time.sleep(3); move(x+12,28); mark('spin'); time.sleep(3); press(); time.sleep(.5); idle(); time.sleep(.5)
    mark('b2'); opt('Options',0); mark('grid'); opt('Options',1); move(560,60); time.sleep(.5)
    mark('b3'); segs(16,32); time.sleep(1); mark('b4'); draw(at((0,14),(7,13),(13,9),(16,5),(15,1),(11,-1),(8,-3),(8,-10),(10,-12),(10,-14),(0,-14)),.9); time.sleep(.7); mark('outline'); shot('film-knob'); time.sleep(1.5)
    mark('b6'); opt('Options',3); time.sleep(1.2); mark('name'); click(188+32*4,185,.8); click(272,217,.8); mark('typed'); names('KNOB'); time.sleep(1); mark('knob')
    mark('c1'); menu('Generate','Spin'); alt('r'); segs(8,16); mark('c1 draw'); draw(at((0,6),(2,6),(2,-16),(0,-16)),1); time.sleep(.7); mark('c1 drawn'); alt('d',1.5); names('DRILL',shade=3,col=1); time.sleep(.5); mark('c1 made')
    mode('Edges'); pick(1); mode('Solid'); cam(2,1); sv('drill'); pick(0,1); mode('Wire'); sv('drillin')
    mark('c2'); menu('Generate','Spin'); alt('r'); segs(24,8); mark('c2 draw'); draw(at((0,-7),(5,-7),(14,-8),(22,-11),(28,-12),(28,-15),(26,-15),(26,-13),(21,-12),(13,-9),(5,-8),(0,-8)),.6); time.sleep(.7); mark('c2 drawn'); alt('d',1.5); names('LID',shade=6,col=2); time.sleep(.5); mark('c2 made')
    mark('c3'); cad.CY=218; menu('Generate','Spin'); alt('r'); segs(8,24); mark('c3 draw'); alt('s'); draw(((0,32),(12,8),(12,-112),(12,-128),(32,-128),(32,-144),(0,-144))); time.sleep(.7); mark('c3 drawn'); alt('d',1.5); names('SCREW',shade=7,col=2); time.sleep(.5); mark('c3 made')
    mark('c4'); fmenu('Generate','Extrude'); mark('c4 draw'); alt('g'); draw(((5,80),(80,80),(80,-80),(5,-80)),1); time.sleep(.7); mark('c4 drawn'); alt('d',1.5); names('SAW',shade=7,col=1); time.sleep(.5); mark('c4 made')
    pick(0,1,2,3,4); time.sleep(.5); mark('c5'); fmenu('Objects','Select'); click(364,261,.6); click(slot(2)[0],slot(2)[1]+16,.8); click(slot(4)[0],slot(4)[1]+16,.8); time.sleep(.5); key('Return'); time.sleep(.6); idle(); time.sleep(.6)
    mark('c5 scale'); fmenu('Objects','Scale'); time.sleep(.8); move(302,253); btn(1,1); time.sleep(.4); move(410,253,t=1.8); time.sleep(.3); btn(1,0); time.sleep(.8)
    for i in range(6):
        if value()==200: break
        tick(404,248)
    if value()!=200: P.communicate(b'q'); sys.exit('scale is %d'%value())
    time.sleep(1); mark('c5 200'); key('Return'); time.sleep(.5); idle(); time.sleep(1); mark('c5 scaled')
    pick(4); mode('Solid'); cam(5,1); sv('saw'); pick(0,4); mode('Hidden'); sv('sawin')
    pick(0,1,2,3,4); mode('Wire'); cam(0,0); time.sleep(.5); mark('c6'); x=MENU['File']; move(x,60); move(x,10); time.sleep(.8); move(x+12,28+16*2); time.sleep(1.5); mark('c6 pressed'); press(); time.sleep(.5); idle(); fsel('KNOB0.3D'); time.sleep(.5); mark('c6 saved')
    cut(0,1,'HOLED','d1'); shot('film-holed'); menu('File','SaveAll'); fsel('KNOB1.3D')
    mark('d3'); pick(0,1,2); time.sleep(.3); mark('d3 picked'); mode('Solid'); cam(2,2); sv('whole')
    mode('Wire'); pick(0,1,2,3); cam(0,0); time.sleep(.5); cut(0,3,'HALF','d4')
    time.sleep(.5); mark('d5'); fmenu('Objects','Home'); time.sleep(1); mark('homed'); mode('Solid'); cam(-1,0,-1); time.sleep(.5); mark('d5 super'); sv('bw')
    menu('File','SaveAll'); fsel('KNOB2.3D'); mark('end')
elif PART==4:     # the program with nothing drawn yet
    move(600,60); press(); time.sleep(1); idle(); time.sleep(1); mark('empty'); shot('film-empty'); time.sleep(2)
elif PART==5:     # the drawing page on the color screen
    move(600,60); press(); time.sleep(1); idle(); menu('Generate','Spin'); alt('g'); move(560,120); time.sleep(1); mark('grid'); shot('film-cgrid'); time.sleep(2)
elif PART==3:     # where the saw stands, from the side
    menu('File','Load'); fsel('KNOB0.3D'); mode('Edges'); pick(4); mode('Solid'); cam(8,2); sv('saw'); pick(0,4); mode('Hidden'); sv('sawin'); mode('Wire'); sv('sawwire')
    load('KNOB1.3D'); CAM[:]=[0,0,0]; pick(0,3); cam(8,2); sv('sawholed'); mark('end')
else:
    menu('File','Load'); fsel('KNOB0.3D'); time.sleep(.5); mark('loaded'); time.sleep(.5)
    mark('f2'); fmenu('Modes','Colors',wait=False); time.sleep(1); click(127,210,1.2); mark('yellow'); click(433,242,1.2); mark('white'); shot('film-colors'); key('Return'); time.sleep(1); idle(); time.sleep(.5); mark('colored')
    pick(0,2); cam(2,1,-1); mode('Solid'); sv('cwhole')
    load('KNOB2.3D'); CAM[:]=[0,0,0]; cam(-1,0,-1); sv('color'); cam(-1,0,7); sv('close')
    menu('File','SaveAll'); fsel('KNOB2C.3D'); mark('end')
time.sleep(1); P.communicate(b'q'); print('recorded',flush=True)
