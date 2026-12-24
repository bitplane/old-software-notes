"""times single commands at a person's speed on an empty A4 sheet: letters and mouse for commands, clicks for positions. Prints the seconds, and what the program says at the end"""
import time
from studio import *
def run(s,name,f):
    s.home(); s.still(); t0=time.time(); f(s); s.still(.1); t=time.time()-t0; print(f'{name}: {t:.1f}',flush=True); print(name,round(t,1),file=open(D+'/command-times.txt','a')); s.home()
def d(keys,*p):
    def f(s):
        s.keys(keys,.2)
        for q in p: s.pt(*q)
        s.key('Escape')
    return f
def m(menu,items,*p):
    def f(s):
        s.menu(menu,*items)
        for q in p: s.pt(*q)
        s.key('Escape')
    return f
def tap(s,*k):
    for x in k:
        if len(x)>1 and x!='Escape': s.type(x)
        else: s.key(x)
        time.sleep(.25)
def part1(s):
    s.new()
    run(s,'line, letters',d('dl',(20,150),(60,170)))
    run(s,'line, menu by mouse',m('Draw',['Line'],(20,140),(60,160)))
    run(s,'box, letters',d('db',(80,140),(120,170)))
    run(s,'circle',d('dcp',(150,155),(165,155)))
    run(s,'arc of three points',d('dac',(200,150),(220,150),(200,130)))
    run(s,'polygon',d('dpp',(240,155),(255,155)))
    run(s,'complex line of 5 points',d('dop',(20,100),(40,120),(60,100),(80,120),(100,100)))
    run(s,'Bezier',d('de',(120,100),(160,100),(140,130)))
    run(s,'text of 10 letters',lambda s:(s.keys('dtp',.2),s.pt(180,100),s.type('TEN LETTER\n'),s.key('Escape')))
    run(s,'dimension',d('mdp',(80,135),(120,135)))
    run(s,'icon line',lambda s:(s.click(622,58),s.pt(20,80),s.pt(60,90),s.key('Escape')))
def part2(s):
    def copy(s): s.keys('ec',.2); s.win('78,138','122,172'); s.pt(80,140); s.pt(80,40); s.key('Escape')
    run(s,'copy with a typed window',copy)
    def move(s): s.keys('em',.2); s.win('78,38','122,72'); s.pt(80,40); s.pt(90,50); s.key('Escape')
    run(s,'move',move)
    def rot(s): s.keys('er',.2); s.win('88,48','132,82'); print('  ',text()[:4]); tap(s,'a','30\n','o'); time.sleep(.2); print('  ',text()[:3]); s.pt(90,50)
    run(s,'rotate',rot)
    run(s,'zoom window',lambda s:(s.keys('iw',.2),s.pt(70,30),s.pt(180,120),s.still()))
    run(s,'zoom all',lambda s:(s.keys('ia',.2),s.still()))
    run(s,'undo',lambda s:s.key('Shift_L+F1'))
    run(s,'erase',lambda s:(s.keys('ee',.2),s.win('88,48','132,82'),s.key('y')))
    run(s,'fill for new objects',lambda s:s.fill('BRICK'))
    run(s,'line style',lambda s:s.style('DASHED'))
    run(s,'layer change',lambda s:s.layer(2))
