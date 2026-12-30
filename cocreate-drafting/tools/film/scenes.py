"""The film, scene by scene. world points in mm go through px(); everything else is screen pixels of the 1280x720 display."""
import sys,time
TICK=48
from rec import *
END=(1203,492); UNDO=(1206,536); ALL=(1200,599)
def s02(r):
    r.cam(sec=0); r.snap(); r.hold(.4)
    r.say('02a'); r.cam(650,200,700,1.6); r.move(560,12); r.at(3.2); r.move(790,14,.5); r.at(5.2); r.cam(sec=1.4); r.wait()
    r.say('02b'); r.move(1217,102); r.move(1217,344,.6); r.at(2.6); r.move(860,704); r.wait()
    r.say('02c'); r.cam(700,480,960,1); r.typ('WINDOW TWO_PTS -260,-45 370,267'); r.typ('END',focus=False)
    r.cam(sec=1.2); r.typ('GRID_FACTOR 5'); r.typ('DOT_GRID ON'); r.wait()
def s03(r):
    r.say('03a'); r.at(3.0); r.menu(102,(1080,435),(933,440)); r.wait()
    r.cam(640,340,960,1.4)
    r.say('03b'); r.pts((40,240),(75,225),(85,180),(95,120),(115,60),(150,10),speed=.9); r.wait()
    r.say('03c'); r.click(*END); r.wait()
def s04(r):
    r.say('04a'); r.menu(102,(1080,435),(933,440)); r.pts((140,0),(115,25)); r.wait(.1)
    r.say('04b'); r.cam(700,480,620,1.2); r.at(.3); r.move(*px(125,18),.6); r.move(*px(133,30),.5); r.move(*px(112,42),.5); r.wait()
    r.cam(700,340,960,1.2)
    r.pts((100,70),(85,120),(75,180),(65,215),(35,230)); r.click(*END)
def s05(r):
    r.say('05a'); r.cam(740,360,1080,1); r.menu(102,(1080,129),(925,134))
    r.pts((0,240),(40,240),(0,230),(35,230),(150,10),(140,0)); r.click(*END); r.wait()
def keep(r,on):
    r.click(1217,256); time.sleep(.6); r.snap()
    ticked=(xd.grab()[248:268,1088:1112].max(2)<90).sum()>TICK
    if ticked!=on: r.click(1093,259); time.sleep(1.2); r.settle(); r.snap(); r.hold(.3)
    r.move(1107,262)
def s06(r):
    r.cam(sec=1.2); r.say('06a'); keep(r,True); r.cam(960,360,760,1); r.sub(1107,354,1037,403); r.cam(sec=1); r.wait()
    r.say('06b'); r.move(*px(60,150)); r.pts((0,120)); r.at(3.2); r.click(*ALL); r.click(*END)
    r.say('06c'); r.cam(493,350,860,1.6); r.move(*px(60,120)); r.wait(.5)
def s07(r):
    r.cam(sec=1.1); r.say('07a'); r.menu(146,(1122,151),(1056,156)); r.cam(560,350,940,1); r.pts((90,120)); r.click(*END); r.wait()
def s08(r):
    r.typ('DOT_GRID OFF'); r.say('08a'); r.cam(640,440,1000,1)
    r.typ('LINE POLYGON -15,230 -15,205'); r.typ('LINE POLYGON 15,230 15,205',focus=False)
    r.typ('ARC CEN_BEG_END 0,205 -15,205 15,205',focus=False,cps=20); r.typ('CIRCLE CENTER 0,205 4',focus=False); r.typ('END',focus=False)
    r.cam(560,230,640,1.2); r.wait(.8)
def s09(r):
    r.cam(sec=1.2); r.say('09a'); r.menu(278,(1120,305),(1048,310)); r.cam(700,480,960,1); r.typ('"clapper"'); r.typ('CYAN',focus=False); r.wait()
    r.cam(sec=1); r.say('09b'); r.menu(102,(1080,151),(940,156)); r.cam(600,430,1000,1.2); r.pts((0,205)); r.typ('12'); r.typ('6',focus=False)
    r.typ('CIRCLE CENTER 0,75 20',focus=False); r.typ('CIRCLE CENTER 0,47 2.5',focus=False,cps=20)
    r.typ('LINE RECTANGLE -5,194.1 5,94.4',focus=False,cps=20); r.typ('LINE RECTANGLE -5,55.6 5,40',focus=False,cps=20); r.typ('END',focus=False)
    r.cam(493,350,840,1.4); r.move(*px(60,60)); r.wait(.8)
PER='CATCH PERMANENT ELEM'
def swing(r,ang,box=False):
    r.cam(560,400,1150,1); r.pts((0,205)); r.typ(ang)
    if box: r.pts((-35,-30),(30,195))
    else: r.click(*ALL)
    r.click(*END)
def measure(r,a,b,cam):
    r.typ('MEASURE_DISTANCE'); r.cam(*cam); r.pts(a,b,post=.3)
def clear(r):
    r.click(860,704,post=.05); xd.key('End'); xd.xdo('key','--repeat',22,'BackSpace'); r.settle(); r.snap()
def s10(r):
    r.say('10a'); r.move(*px(0,205)); r.move(*px(0,75),.5); r.at(4); r.cam(sec=1.2); r.wait(.2)
    r.say('10b'); keep(r,False); r.sub(1107,332,1037,359); swing(r,'33'); r.wait()
    r.cam(620,330,560,1.2); r.move(*px(90,102)); r.say('10c'); r.typ(PER); r.typ('MEASURE_DISTANCE',focus=False); r.cam(800,540,640,1.2)
    r.pts((90.25,102.2),(98.85,104.5),post=.4); r.move(760,680); r.wait()
    r.say('10d'); r.at(1.7); r.cam(660,390,420,1.5); r.move(*px(76,78)); r.at(4.6); r.cam(500,350,900,1.6); r.wait()
    clear(r); r.typ('CATCH PERMANENT ALL'); r.cam(sec=1); r.say('10e'); r.typ('MODIFY ROTATE CENTER 0,205 -33 ALL',focus=False,cps=22); r.typ('END',focus=False); r.wait(.4)
def s11(r):
    r.say('11a'); r.at(.3); r.menu(124,(1128,129),(1010,134),(939,183)); r.cam(480,350,960,1.2); r.pts((0,205),(0,75),(-185,140)); r.click(*END)
    r.wait(); r.cam(330,340,620,1.2); r.move(*px(-160,120)); r.say('11b'); r.wait(.5)
def s12(r):
    r.cam(sec=1.1); r.say('12a'); r.menu(256,(1107,442),(1037,491)); r.cam(560,400,1100,1); r.pts((0,75),(0,15)); r.at(4.2); r.pts((-30,105),(35,30)); r.click(*END); r.wait()
    r.cam(470,360,900,1.3); r.say('12b'); r.move(*px(12,110)); r.at(3.0); r.move(*px(-172,110)); r.cam(330,380,600,1.3); r.wait(.5)
def s13(r):
    r.cam(sec=1.2); r.say('13a'); keep(r,True); r.sub(1107,332,1037,359); swing(r,'27.5',True); r.wait()
    r.cam(650,440,600,1.2); r.say('13b'); r.typ(PER); r.typ('MEASURE_DISTANCE',focus=False); r.cam(800,570,640,1.2)
    r.pts((107.04,42.7),(120.2,50.5),post=.4); r.move(760,680); r.wait()
    r.say('13c'); r.at(1); r.cam(660,480,420,1.3); r.move(*px(92,30)); r.wait(.7)
    clear(r); r.typ('CATCH PERMANENT ALL')
def s14(r):
    r.cam(700,480,960,1.1); r.say('14a'); r.typ('INIT_PART "strike"',focus=False); r.typ('GATHER 0.3,2 112,198',focus=False); r.typ('END',focus=False); r.cam(560,380,1000,1); r.wait(.5)
def s15(r):
    r.say('15a'); r.typ('EDIT_PART "clapper"'); r.typ('DIM_DIAMETER',focus=False); r.pts((16,27),(60,-32)); r.wait()
    r.say('15b'); r.typ('DIM_LINE HORIZONTAL'); r.pts((-5,-20),(5,-20),(-35,-36)); r.typ('DIM_DIAMETER 3.6,209.8'); r.pts((180,212)); r.click(*END); r.wait()
    r.cam(sec=1.2); r.say('15c'); r.typ('TEXT_SIZE 10'); r.typ('TEXT YELLOW "SCHOOL BELL CLAPPER"',focus=False); r.pts((180,130)); r.typ('TEXT YELLOW "SIZES IN MM"'); r.pts((180,110)); r.click(*END); r.wait()
def s16(r):
    r.cam(700,480,960,1); r.say('16a'); r.typ('STORE MI ALL DEL_OLD "bell.mi"'); r.typ('STORE MI "clapper" DEL_OLD "clapper.mi"',focus=False); r.typ('END',focus=False); r.wait()
    r.cam(sec=1); r.say('16b'); r.typ('EDIT_PART TOP'); r.typ('DELETE ALL',focus=False); r.typ('CONFIRM',focus=False); r.typ('END',focus=False); r.typ('LOAD "clapper.mi"',focus=False); r.wait()
    r.typ('WINDOW FIT',focus=False); r.typ('END',focus=False); r.move(900,600); r.cam(600,370,1130,1.4); r.say('16c'); r.wait(.8)
def s17(r):
    r.cam(sec=1); r.typ('DELETE ALL'); r.typ('CONFIRM',focus=False); r.typ('END',focus=False); r.say('17a'); r.typ('LOAD "bell.mi"',focus=False); r.typ('WINDOW TWO_PTS -260,-45 370,267',focus=False,cps=24); r.typ('END',focus=False); r.typ('EDIT_PART "clapper"',focus=False,cps=24); r.wait()
    r.cam(520,360,1010,2.5); r.move(*px(150,60)); r.say('17b'); r.wait(2.2)
def s18(r):
    r.cam(640,370,1100,0); r.move(*px(150,60)); r.snap(); r.say('17b'); r.cam(640,360,1280,4); r.at(1.5); r.move(*px(108,43),.4); r.wait(2.4)
def s01(r):
    r.cam(640,360,1280,0); r.move(*px(-60,150)); r.snap(); r.hold(.5); r.say('01a'); r.cam(500,300,640,6); r.at(1.2); r.move(*px(-8,205),.6); r.at(3.6); r.move(*px(-22,15),.4); r.wait()
    r.say('01b'); r.cam(460,390,730,2); r.move(*px(-175,110),.6); r.at(2.6); r.move(*px(108,43),.4); r.cam(600,480,440,2.4); r.wait(.9)
