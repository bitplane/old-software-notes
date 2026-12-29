"""the whole film, one mark per script line"""
from model import *
def pause_rec(on): PAUSE[0]=on; time.sleep(0.3)
def clear_tape():
    for k in ('F1','e','t','c'): press(k,0.15,0.6)
    time.sleep(1)
def write_tape(name):
    press('F6',0.15,1.5); press('Tab',0.15,0.5)
    for ch in name: press({'.':'period','-':'minus'}.get(ch,ch),0.1,0.2)
    press('Return',0.15,3)
def answer(k,want):
    for i in range(4):
        press(k,0.15,1.0)
        if want in screen(): return
    raise SystemExit('no %r after %s:\n%s'%(want,k,screen()))
def drawing():
    pts=ngon(R0)
    mark('a01'); time.sleep(1.5); mark('a02'); time.sleep(0.5); mark('a03'); time.sleep(0.5); mark('a04'); time.sleep(0.5)
    mark('a05'); time.sleep(1); press('1',after=0.8); press('Return',after=5)
    mark('a06'); time.sleep(1.5)
    mark('a07'); time.sleep(1); press('o',after=3)
    mark('a08'); time.sleep(1); move(*pts[0]); press('s',after=1.5)
    mark('a09'); 
    for i,p in enumerate(pts[1:]):
        if i==2: mark('a10')
        if i==6: mark('a11')
        move(*p); press('l',after=0.9)
    mark('a12'); time.sleep(1); press('e',after=5)
    mark('a13'); plane(3); time.sleep(1)
    mark('a14'); plane(8); magto(1.1,R0); time.sleep(1)
    mark('a15'); plane(10); magto(2.0,R0); time.sleep(1.5)
    mark('a16'); plane(14); magto(2.3,R0); plane(20); magto(2.5,R0); time.sleep(1)
    mark('a17'); plane(50); magto(2.7,R0); time.sleep(1)
    mark('a18'); plane(66); magto(3.1,R0); plane(76); magto(3.7,R0); time.sleep(1)
    mark('a19'); plane(80); magto(4.0,R0); time.sleep(3)
    mark('a20'); time.sleep(1); press('c',after=4); shot('ask'); press('y',after=5)
def saving():
    mark('a21'); press('q',after=6); waitfor('MAIN MENU')
    pause_rec(True); clear_tape(); pause_rec(False); time.sleep(1)
    press('5',after=0.8); press('Return',after=2); waitfor('File name')
    for ch in 'bell': press(ch,after=0.5)
    press('Return',after=2); waitfor('press any key'); time.sleep(2); press('r',after=8); waitfor('MAIN MENU'); time.sleep(1)
    pause_rec(True); write_tape('bell.tzx'); pause_rec(False); time.sleep(1)
def display():
    mark('a22'); press('6',after=0.8); press('Return',after=2); wait_still(4)
    mark('a23'); turn(77,'7'); wait_still(3)
    mark('a24')
    while dmag()<3.0: tapw('m',timeout=25); wait_still(2)
    wait_still(4)
    mark('a25'); turn(119,'7'); wait_still(3); time.sleep(2); turn(77,'6'); wait_still(5)
    mark('a26'); until('p','PICTURE'); time.sleep(1); press('h',0.3,1); wait_still(8,200); shot('take-hidden')
    mark('a27'); time.sleep(1); until('c','Border')
    for k,w in zip('11706',['Banner paper','Banner ink','Screen paper','Screen ink','Keep']): answer(k,w)
    wait_still(4)
    mark('a28'); time.sleep(1); until('s','Above'); time.sleep(1.5); answer('a','Left'); time.sleep(1.5)
    press('l',0.3,0.1)
    mark('a29'); wait_still(10,250)
    mark('a30'); time.sleep(3); shot('take-shaded'); mark('end')
if __name__=='__main__':
    start(); th=rec('film'); 
    try:
        drawing(); saving(); display()
    finally:
        stop('film',th)
    clear_tape(); until('k','Title')
    for ch in 'bell': press(ch,after=0.5)
    press('Return',after=2); press('r',after=8); write_tape('bellscr.tzx'); print(screen()); print('TAKE DONE')
