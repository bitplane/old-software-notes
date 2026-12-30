#!/usr/bin/env python3
"""The film's mouse and keyboard work, one recording per narration line.
perform.py [--rehearse] FIRST LAST   (cue numbers; order of the take is 02..30 then 01)"""
import sys,time,wave,json,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import drive as D
W=D.W; C=D.C
REH=False
import ocr
ZOOMED=False
off=[0.0,0.0]
def P(x,y):
    if ZOOMED:   # ZW (24,20)-(42,32)
        return (267.5+(x-33)*26.46, 174.6-(y-26)*26.46)
    return (x*8.733, 349.2-y*8.733)
def aim(x,y):
    px,py=P(x,y); return (min(534,max(1,round(px+off[0]))), min(349,max(1,round(py+off[1]))))
def go(x,y,t=None):
    """moves there, reads where the program says the cross is, and corrects"""
    D.move(*aim(x,y),t)
    s=26.46 if ZOOMED else 8.733
    for k in range(5):
        C.wait(.12)
        r=ocr.read(C.image()) if C.path else None
        if r is None or ZOOMED: return
        ex,ey=x-r[0],y-r[1]
        if abs(ex)<.2 and abs(ey)<.2: return
        print('  correct',x,y,'read',r,flush=True)
        off[0]+=max(-60,min(60,ex*s)); off[1]-=max(-60,min(60,ey*s)); D.move(*aim(x,y),.3)
    print('  MISSED',x,y,ocr.read(C.image()),flush=True)
def click(x,y,w=.45): C.idle(); go(x,y); C.wait(.15); D.press(1); C.wait(w); C.idle()
def penup(w=.5): C.wait(.2); D.press(3); C.wait(w)
def menu(y,w=.9): C.idle(); D.move(578,y); C.wait(.25); D.press(3); C.wait(w)
def t(s,w=.6): C.idle(); D.typ(s); C.wait(w)
def ent(s,w=.9): C.idle(); D.typ(s); C.wait(.15); D.key('Return'); C.wait(w)
def mv(x,y,w=.4): D.move(x,y); C.wait(w)
T0=0
def until(sec):
    if not C.path: return
    while C.frames()<T0+sec*D.FPS: time.sleep(.004)

def c01(): mv(505,330,3.0); D.move(560,385,2.5)
def c02(): mv(300,180,1.2); D.move(150,110,1.6); D.move(390,250,1.8)
def c03():
    mv(75,30,1.0); D.move(280,30,1.2); until(2.4); mv(95,340,.5); D.move(200,340,1.0); until(5.0); mv(560,80,.3); D.move(562,250,1.4)
def c04():
    mv(330,250,.2); t('LI'); until(3.2); ent('40',1.6); ent('60',1.2); until(7.6); t('ZL',1.5)
def c05():
    mv(300,200,.2); t('GS'); ent('.5'); until(2.6); t('SG',1.0)
    go(8,8); go(20,14); go(31,22); go(36,30)
def c06():
    until(1.0); menu(73 if False else 41); until(3.8); menu(41,.1) if False else None; D.move(578,73); C.wait(.4); D.press(3); C.wait(.8)
def c07():
    click(4,0); click(7.5,36,1.0); until(4.2); t('RE'); click(52.5,0); click(56,36,.8)
def c08():
    t('RE'); click(7.5,3); click(52.5,6,1.0); until(3.4); t('RE'); click(7.5,32); click(52.5,35,.8)
def c09():
    go(14.5,9); until(5.0); D.press(1); C.wait(.6)
    click(14.5,6); click(9.5,6); click(9.5,9,.5); until(8.6); penup()
def c10():
    until(1.4); menu(185); 
    for p in [(9.5,9),(10.5,11),(9.5,16),(10,21),(10.5,26),(9.5,29)]: click(*p,.45)
    until(7.2); t('PU',1.0)
def c11():
    click(9.5,29); click(9.5,32); click(14.5,32); click(14.5,29,.4); go(17,9); penup()
def c12():
    menu(185)
    for p in [(14.5,9),(13.5,11),(14.5,16),(14,21),(13.5,26),(14.5,29)]: click(*p,.4)
    until(4.2); t('PU',1.0)
def c13():
    until(1.6); menu(105); click(12,16,.7); click(13,16,.8)
def c14():
    menu(89); click(12,23,.6); click(12,24.5,.8); until(3.0); ent('4',1.2)
def c15():
    until(1.6); menu(217); menu(57); menu(105); until(6.0); click(9,5.5); click(15,32.5,.8)
def c16():
    ent('SPLAT',.8); click(12,6,1.0)
def c17():
    menu(41); ent('SPLAT',.8); click(18,6,1.0)
def c18():
    for x in (24,30,36,42,48): t('CP',.25); ent('SPLAT',.4); click(x,6,.35)
def c19():
    go(12,12); go(48,12,2.6)
def c20():
    mv(300,200,.2); t('ZW'); click(24,20,.5); zw(42,32)
def zw(x,y):
    global ZOOMED
    click(x,y,2.0); ZOOMED=True
def c21():
    t('MD'); click(31.5,26,.6); click(34.5,26,.6)
def c22():
    D.key('Escape'); C.wait(.5); until(1.8); t('C2'); click(33,26,.8); click(35,26,1.0)
def c23():
    go(31.5,26); C.wait(1.2); go(34.5,26,1.2)
def c24():
    global ZOOMED
    t('LL',1.2); until(2.4); t('ZL',2.0); ZOOMED=False; C.idle(45,40)
def words(s):
    for ch in s:
        D.typ(ch); C.idle(14,4)
        if ch==' ': C.wait(.45)
    C.wait(.6); D.key('Escape'); C.wait(.8)
def c25():
    t('TS'); ent('1.5'); t('TP'); click(8,36.5,.6); words('7 SPLATS ON 6 IN. CENTERS')
def c26():
    t('TP'); click(8,.5,.6); words('26 LONG  5 WIDE  3 AT WAIST')
def c27():
    menu(73); ent('SPLAT',1.0); D.key('Return'); C.wait(2.0)
def c28():
    t('SD',.8); D.key('Return'); C.wait(2.0); until(3.0); t('SA',.8); D.key('Return'); C.wait(2.5)
def c29():
    t('DM',1.5); C.idle(45,40); t('ZL',2.0); C.idle(45,40)
def c30():
    mv(560,360,.5)

def dur(n):
    with wave.open(f'{W}/voice/{n:02d}.wav') as f: return f.getnframes()/f.getframerate()
if __name__=='__main__':
    REH='--rehearse' in sys.argv; args=[a for a in sys.argv[1:] if not a.startswith('--')]
    order=list(range(2,31))+[1]
    a,b=int(args[0]),int(args[1])
    ZOOMED = order.index(20) < order.index(a) <= order.index(24) if a in order else False
    for n in order[order.index(a):order.index(b)+1]:
        name=f'{n:02d}'
        t1=time.time(); D.rec('reh' if REH else name); T0=C.frames(); C.idle(8,4)
        C.wait(.3); globals()['c'+name]()
        if not REH:
            act=(C.frames()-T0)/D.FPS; until(dur(n)+.7); got=D.stop(); D.shot('r'+name); print(name,'voice %.1f actions %.1f frames %d wall %.0fs'%(dur(n),act,got,time.time()-t1),flush=True)
        else:
            C.wait(1.0); D.stop(); D.shot('r'+name); print(name,'%.0fs'%(time.time()-t1),flush=True)
