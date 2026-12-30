"""The whole film in one take, frame by frame, without sound: cues say where each line begins and which frames are
somebody working (kept at real speed) or the program working (may be shortened).  tools/box bash run.sh film.py"""
import json,struct,zlib,shutil
from hd import *
class Rec:
    def __init__(s,f): s.f=open(f,'wb'); s.n=0; s.last=None
    def write(s,b):
        if b!=s.last: s.last=b; s.z=zlib.compress(b,1)
        s.f.write(struct.pack('<I',len(s.z))+s.z); s.n+=1
def say(i): b.cue('say',i); print(i,b.n//50,flush=True)
def on(): b.cue('act',1)
def off(): b.cue('act',0)
def settle(low,quiet=1.6,limit=60):
    b.wait(low); b.still(quiet,limit)
def cmd(t,w=3.0,gap=.22,enter=True):
    "type a command at the # prompt"
    b.cue('new'); on(); b.type(t,gap)
    if enter: b.wait(.35); b.ret(.3)
    off(); b.wait(w)
def enter(w=3.0,quiet=None):
    on(); b.ret(.4); off(); b.wait(w)
    if quiet: b.still(quiet,40)
def at(x,y,w=2.8,mark=None):
    on()
    for i in range(8):
        px,py=b.goto(x,y)
        if (px,py)==(x,y): break
        off(); b.wait(2); on()
    assert (px,py)==(x,y),(x,y,px,py)
    b.wait(.25); b.fire(after=.35); off(); b.wait(w)
    if mark: b.cue(*mark)
def semi(): on(); b.type(';'); b.wait(.3); off(); b.wait(3.2)
def rep(): cmd('rep',w=6); b.still(4,60)
def view(v): b.cue('view',v)
def note(*a): b.cue('note',list(a))
def size(k,v): b.cue('size',k,v)
def film():
    view('full'); b.wait(.5)
    say('b1'); on(); b.wait(.3); b.goto(270,4); b.wait(.3); b.goto(270,148); b.wait(.3); b.goto(120,90); off(); b.wait(2.5)
    say('b2'); on(); b.wait(.6); view('menu'); b.goto(272,20); b.wait(2.2); b.goto(160,100); off(); view('full'); b.wait(2)
    say('c1'); view('draw'); note('new','start a clean drawing'); cmd('new',w=3)
    say('c2'); note('ins lin hor len 16','insert, line, horizontal, length 16 feet'); cmd('ins lin hor len 16',w=2.5)
    say('c3'); at(22,148); at(202,148); enter(3); size('ground','16 ft')
    say('d1'); note('ins lin ver len 8','insert, line, vertical, length 8 feet'); cmd('ins lin ver len 8'); at(78,148); at(78,110); enter(3); size('walls','8 ft')
    say('e1'); note('tra copy','translate, copy: the first one stays'); cmd('tra copy')
    say('e2'); note('tra copy','pick the wall, then ;'); at(78,110); semi()
    say('e3'); note('tra copy','from a point, to a point'); at(78,148); at(146,148); enter(3); size('width','6 ft')
    say('e4'); note('rep','repaint'); rep()
    say('f1'); view('draw'); note('ins lin hor','level line, from here to there'); cmd('ins lin hor'); at(78,76); at(146,76); enter(3)
    say('g1'); note('ins lin','a line between two points'); cmd('ins lin'); at(68,84); at(112,49); enter(3)
    say('g2'); note('tra copy','copy the rafter up to the peak'); cmd('tra copy'); at(90,67); semi(); at(68,84); at(112,49); enter(3)
    say('g3'); note('rep','repaint'); rep()
    say('h1'); note('mir','mirror: turns a thing over'); cmd('mir'); at(134,31); semi(); at(56,49); at(176,49); enter(3)
    note('rep','repaint'); rep(); say('h2'); size('rafters','two, alike'); view('house'); b.wait(4.5)
    say('i1'); view('draw'); note('ver','verify: ask about one thing'); cmd('ver'); at(90,67,w=4)
    b.still(2.5,30); view('text'); say('i2'); size('rafters','5.515 ft'); b.wait(4.5); b.png('ver1')
    say('i3'); view('draw'); note('rep','repaint'); rep(); note('ver','verify: the other rafter'); cmd('ver'); at(134,67,w=4)
    b.still(2.5,30); view('text'); say('i4'); b.wait(4); b.png('ver2')
    view('draw'); note('rep','repaint'); rep()
    say('j1'); view('menu'); note('','pointed at, not typed'); b.cue('new'); on(); b.goto(270,4); b.wait(.4); b.fire(after=.4); off(); b.cue('typed','ins '); b.wait(3)
    on(); b.goto(270,68); b.wait(.4); b.fire(after=.4); off(); b.cue('typed','ins box '); b.wait(3); view('draw'); enter(3)
    say('j2'); note('ins box','insert box: two corners'); at(95,148); at(129,94); enter(3); size('door','3 x 6 ft')
    say('k1'); view('door'); note('ins box','a box for each hinge'); cmd('ins box'); at(95,99); at(105,102); enter(3); cmd('ins box'); at(95,137); at(105,140); enter(3); size('hinges','two')
    say('l1'); note('ins arc','arc through three points'); cmd('ins arc'); 
    say('l2'); at(117,98); at(103,109); at(117,120,w=5); enter(6,quiet=2)
    say('l3'); note('ins arc','same ends, flatter middle'); cmd('ins arc'); at(117,98); at(110,109); at(117,120,w=5); enter(6,quiet=2)
    note('rep','repaint'); rep(); view('door'); say('l4'); size('moon','one'); b.wait(5.5)
    view('full'); say('m1'); note('sta','status: what is in the drawing'); cmd('sta',w=4); b.still(2.5,30); b.wait(4.5); b.png('sta')
    say('n1'); note('fil privy','file: save it under a name'); cmd('fil privy',w=8,gap=.3); b.still(3,30); enter(4); b.png('saved')
    say('n2'); note('','machine off and on again'); b.wait(2); on(); b.wait(2.0); b.reset(); off(); b.cue('new'); b.wait(.3); b.stick()
    b.wait(4); say('n3'); b.wait(16); b.still(3,60); note('2','2. run home designer'); b.png('boot')
    b.cue('new'); on(); b.type('2'); b.wait(.6); b.ret(.5); off()
    t=0
    while b.io(0xd015)[0]&1==0 and t<200: b.wait(2); t+=2
    b.wait(5); b.stick(); b.png('again')
    say('n4'); view('draw'); note('new','a clean sheet first'); cmd('new',w=3); note('loa privy','load it back'); cmd('loa privy',w=6,gap=.25); b.still(4,60)
    enter(3); on(); b.goto(232,70); off(); b.wait(1.5); b.png('loaded'); view('house'); say('n5'); b.wait(5)
    say('z1'); b.wait(6); b.cue('keep','final'); b.png('final'); b.wait(.5)

b=HD.start(); boot(b); cmd('new',w=3); b.ret(2)
json.dump(b.palette(),open('raw/pal.json','w'))
b.cues=[]; b.rec=Rec('raw/film.raw')
try: film()
finally:
    json.dump(b.cues,open('raw/film.json','w')); b.rec.f.close(); print('frames',b.rec.n,b.rec.n/30,flush=True); b.rec=None
shutil.copy('disk/data.d64','raw/data.d64')
