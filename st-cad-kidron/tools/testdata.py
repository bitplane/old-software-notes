"""testdata.py PART - draws the test drawings in ST CAD 1.2, on top of st.py. Each part needs a fresh start of the program."""
import sys
from st import *
P=sys.argv[1]
def away(): move(639,399); time.sleep(.3)
def done(n):
    away(); shot('d-'+n); save(n); size(n+'.CAD')
def note(t,x,y): opt("text style",1); cmd("text"); cmd(t); L(x,y)   # without a command in between, every third text or so landed at the place of the one before
start()
if P=='A':
    done('EMPTY')
    two('line',40,330,140,360); cmd('kline'); L(170,320); two('frame',220,310,300,365); two('circle',100,100,140,60); two('oval',300,120,360,150)
    two('arc',120,250,170,290); cmd('point'); L(420,250); note('Oak 45 mm',460,300); done('KINDS')
if P=='B':
    two('line',40,60,240,90); two('frame',300,60,420,130); two('arc',120,250,180,280); note('Ash',300,250); done('PLAIN')
if P=='C':
    opt('line style',4); opt('set arc',300,2100); opt('text style',4); opt('paint style',11); cmd('paint on')
    two('line',40,60,240,90); two('frame',300,60,420,130); two('arc',120,250,180,280); note('Ash',300,250); done('STYLED')
if P=='D':
    two('line',40,60,240,90); two('line',40,100,240,130); two('frame',300,60,420,130); done('BEFORE'); cmd('undo',1); done('UNDONE')
if P=='E':
    two('circle',150,150,100,200); two('oval',300,200,240,150); two('frame',300,330,200,260); done('LEFTWARD')
if P=='M':
    two('line',340,120,540,180); two('circle',100,240,140,240); two('oval',300,240,340,280); note('Medium',400,320); done('MEDIUM')
if P=='N':
    t=time.time(); opt('set grid',20); cmd('grid')
    two('frame',50,60,578,120); two('line',190,60,190,120); two('line',290,60,270,120)
    for x in (370,450,530): two('line',x,60,x,120)
    two('frame',404,84,416,96)
    for s,x in(('Back 35',85),('Side',210),('Side',310),('Front 20',378),('Lid 20',465),('Fl 12',534)): note(s,x,55)
    two('frame',100,200,220,360); two('frame',148,238,172,262); two('line',90,196,230,196); note('Front',140,385)
    cmd('line'); L(320,360); R(320,160)
    for x,y in((440,200),(440,360),(320,360)): cmd('kline'); L(x,y)
    two('line',310,152,460,202); note('Side',360,385); note('Board 15',50,145); print('seconds',round(time.time()-t)); done('NESTBOX')

if P=='T':
    for i in range(12): cmd('text'); cmd('N%d'%i); L(60+45*i,60+20*(i%5))
    done('STRAY')
if P=='U':
    for i in range(12): note('N%d'%i,60+45*i,60+20*(i%5))
    done('STRAY2')
if P=='V':
    for i in range(12): cmd('point'); L(60+45*i,60+20*(i%5))
    for i in range(12): cmd('kline'); L(60+45*i,200+20*(i%5))
    done('STRAY3')
