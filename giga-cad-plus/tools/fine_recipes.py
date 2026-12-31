from vc import *
R={}; START={}; NOSAVE=set()
def rec(f): R[f.__name__.replace('_','-')]=f; return f
BASE=[(-40,30),(40,30),(40,-30),(-40,-30)]
def base(): surface(BASE, fix=False)
@rec
def rect(): base(); fix()
@rec
def move_y(): base(); tr('6',25); fix()

def goto(y, z):   # move the cross there without firing
    poke(0x4fbf, fl(160+y)); poke(0x4f2c, fl(100-z)); at(160+y, 100-z); time.sleep(0.8)
def ask(v, t=2):
    text(str(v).ljust(6), 0.4); key('Return', 0.5); wait(t)
def arc(start, centre, n, angle):
    P2(*start); goto(*centre); key('c', 0.5); wait(1.5); ask(n, 1.2); ask(angle, 2)
@rec
def triangle(): surface([(0,40),(50,-30),(-30,-30)], fix=False); fix()
@rec
def triangle_mirrored(): surface([(0,40),(50,-30),(-30,-30)], fix=False); tr('9',-1); fix()
@rec
def concave(): surface([(-40,40),(-10,40),(-10,-10),(40,-10),(40,-40),(-40,-40)], fix=False); fix()
@rec
def circle_8(): arc((0,40),(0,0),8,360); end(); wait(1.5); fix()
@rec
def circle_24(): arc((0,40),(0,0),24,360); end(); wait(2); fix()
@rec
def arc_90(): arc((30,30),(0,0),6,90); P2(0,0); end(); wait(1.5); fix()
@rec
def arc_270(): arc((0,40),(0,0),9,270); P2(0,0); end(); wait(1.5); fix()
OUT=[(-50,40),(50,40),(50,-40),(-50,-40)]
def hole(pts):
    key('at', 0.5); wait(1)
    for p in pts: P2(*p)
@rec
def hole_square():
    for p in OUT: P2(*p)
    hole([(-20,20),(20,20),(20,-20),(-20,-20)]); end(0.5); wait(2); shot('hole-placing'); fix(); fix()
@rec
def hole_two():
    for p in OUT: P2(*p)
    hole([(-35,20),(-10,20),(-10,-20),(-35,-20)]); hole([(10,20),(35,20),(35,-20),(10,-20)]); end(0.5); wait(2); fix(); fix()
@rec
def moved_x(): base(); tr('4',50); fix()
@rec
def moved_z(): base(); tr('5',20); fix()
@rec
def turned_x(): base(); tr('1',30); fix()
@rec
def turned_z(): base(); tr('2',30); fix()
@rec
def turned_y(): base(); tr('3',30); fix()
@rec
def stretched_y(): base(); tr('9',2); fix()
@rec
def stretched_z(): base(); tr('8',0.5); fix()
@rec
def stretched_all(): base(); tr('0',1.5); fix()
@rec
def move_frac(): base(); tr('6','0.3125'); fix()
@rec
def move_far(): base(); tr('6',1500); tr('5',-1000); fix()
SMALL=[(-30,20),(30,20),(30,-20),(-30,-20)]
def small(): surface(SMALL, fix=False)
def dup(): key('plus', 0.5); wait(1)
@rec
def box(): base(); dup(); tr('4',80); key('asterisk',0.5); wait(3); fix()
@rec
def box_open(): base(); dup(); tr('4',80); key('Shift_R+asterisk',0.8); wait(3); fix()
@rec
def copy_apart(): small(); tr('6',-60); dup(); tr('6',120); fix()
def again(): menu('flaechen',0.5); wait(1.5)
@rec
def two_surfaces(): small(); tr('6',-60); fix(); again(); small(); tr('6',60); fix()
@rec
def two_reversed(): small(); tr('6',60); fix(); again(); small(); tr('6',-60); fix()
def korr(k): menu('korr',0.5); wait(1); key(k,0.5); wait(2)
@rec
def deleted_first():
    R['two-surfaces'](); korr('a'); shot('sel'); key('l',0.5); wait(3); shot('after-del'); key('End',0.5); wait(2)
@rec
def lifted_moved():
    R['two-surfaces'](); korr('a'); key('asciicircum',0.5); wait(3); tr('5',50); fix(); shot('lift'); key('End',0.5); wait(2)
def edges(v): key('Shift_L+v',0.6); wait(1); ask(v, 1.5)
def part(name): key('Shift_L+m',0.6); wait(1); ask(name.ljust(16), 1.5); key('j',0.5); wait(1.5)
@rec
def edges_ja(): base(); edges('ja'); key('v',0.6); wait(1); shot('ja'); fix()
@rec
def part_named(): base(); part('blatt'); key('m',0.6); wait(1); shot('part'); fix()
@rec
def part_empty(): base(); part('blatt'); fix()
PROF=[(0,30),(30,30),(30,-30),(0,-30)]
def rot(prof, n, angle=360, lines='nein', name='rolle'):
    key('r',0.5); wait(1)
    for p in prof: P2(*p)
    shot('rot-prof'); end(0.5); wait(2); ask(n,1); ask(angle,1); ask(lines,1); ask(name,6); shot('rot-placed'); fix(2)
@rec
def rot_cylinder(): rot(PROF,8)
@rec
def rot_cylinder_lines(): rot(PROF,8,360,'ja')
@rec
def rot_half(): rot(PROF,4,180)
@rec
def rot_cone(): rot([(0,30),(30,-30),(0,-30)],6,360,'nein','kegel')
def mak(k): menu('makro',0.5); wait(1); key(k,0.5); wait(1.5)
def blatt(): surface(SMALL, fix=False); tr('6',-60); part('blatt'); key('m',0.6); wait(1); fix()
def loose(): again(); small(); tr('6',60); fix()
@rec
def part_and_loose(): blatt(); loose()
@rec
def part_all(): R['two-surfaces'](); mak('c'); shot('mc'); ask('alles'.ljust(16),3); shot('mc2'); end(); wait(2)
@rec
def part_copy(): blatt(); mak('a'); ask('blatt'.ljust(16),1.5); ask('kopie'.ljust(16),3); shot('ma'); tr('6',120); fix()
@rec
def part_deleted(): blatt(); loose(); mak('b'); ask('blatt'.ljust(16),3); shot('mb'); end(); wait(2)
F3='69'
@rec
def matrix_applied(): small(); key(F3,0.5); wait(1); tr('2',30); tr('6',40); key(F3,0.5); wait(1); key('67',0.5); wait(2); shot('f1'); fix()
@rec
def repeat_fan():
    small(); tr('6',60); key(F3,0.5); wait(1); tr('3',45); key(F3,0.5); wait(1); key('w',0.5); wait(1.5); shot('w1'); ask('plus' if False else '+',1.5); shot('w2'); ask(5,1.5); shot('w3'); ask('fan'.ljust(16),18); shot('w4'); fix(5); shot('w5'); fix(5); shot('w6')
@rec
def empty(): pass
START['empty']='menu_empty'; NOSAVE.add('empty')
@rec
def sphere():
    key('r',0.5); wait(1); arc((0,40),(0,0),10,180); end(0.5); wait(3); ask(20,1); ask(360,1); ask('nein',1); ask('kugel'.ljust(12),45); shot('sph'); fix(20)
@rec
def point_pulled():
    base(); key('period',0.5); wait(2); shot('pp1'); joy('f'+'u',0.6,0.3); wait(1); joy('r',0.3,0.3); wait(1); shot('pp2'); key('period',0.5); wait(5); shot('pp3'); fix(3)
@rec
def quad_3d():
    menu('d3',0.5); wait(3); shot('q0')
    for i,mv in enumerate((('l',0.5),('u',0.4),('r',0.9),('d',0.6))):
        joy(*mv); wait(1)
        if i==2: joy('fu',0.6); wait(1)
        key('asciicircum',0.5); wait(1.5); shot(f'q{i+1}')
    end(0.5); wait(3); shot('q5')
START['quad-3d']='empty'
@rec
def mixed():
    for p in ((-130,70),(-40,70),(-40,0),(-130,0)): P2(*p)
    hole([(-110,50),(-60,50),(-60,20),(-110,20)]); end(0.5); wait(2); fix(); fix()
    again(); P2(-85,-20); goto(-85,-55); key('c',0.5); wait(1.5); ask(12,1.2); ask(360,2); end(); wait(2); fix()
    again(); key('r',0.5); wait(1)
    for p in PROF: P2(*p)
    end(0.5); wait(2); ask(8,1); ask(360,1); ask('ja',1); ask('saeule'.ljust(14),6); tr('6',60); fix(2)
    again(); surface([(100,60),(140,60),(120,20)], fix=False); edges('ja'); key('v',0.6); wait(1); part('dach'); key('m',0.6); wait(1); fix()
