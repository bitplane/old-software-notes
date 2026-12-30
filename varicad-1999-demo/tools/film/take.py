"""The whole drawing, in segments: take.py a|b|c|d|e"""
import os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

WHOLE=(0,0,1280,720); PROMPT=(0,360,640,360); PICT=(0,30,1152,648)
def cm(c): camera(*c)
def pc(x,y,**k): k.setdefault('after',0.45); k.setdefault('hold',False); click(x,y,**k)
def rc(x=640,y=360,after=0.8): click(x,y,3,after=after)
def S(x,y): return (round(101+5.903*(x-166.69)), round(600-5.903*(y-84.5)))     # 2D sheet, zoom window
def p(x,y,**k): pc(*S(x,y),**k)
def cmd(s, after=0.8): typ(s, per=5, after=0.2); key('Return', after=after)
def esc(n=1):
    for i in range(n): xdo('key','Escape'); add(settle(0.2,0.3),3)
def shell(*a):
    subprocess.run(['bash', W+'/tools/x.sh', *a], check=True, timeout=60)
def restore():
    subprocess.run(['bash', W+'/tools/restore.sh'], check=True, timeout=60)

def a1():
    move(640,360); cmd('vyv', 1.2); cm((320,0,640,360)); wait(0.5)
    pc(700,345); typ('kladka'); key('Return', after=1.2); wait(1.2); key('Return', after=1.5)
def a2():
    cm(WHOLE); pc(1231,548, after=0.8); pc(452,474); pc(828,281, after=1.2)
def a3():
    cm(WHOLE); pc(1171,157, after=1.0)
    cm((0,40,960,540))
    for q in [(190,116),(210,116),(210,124),(205,124),(205,136)]: p(*q)
def a4():
    cm((60,90,768,432))
    for q in [(210,136),(210,150),(206,150),(203,141),(197,141),(194,150),(190,150),(190,136),(195,136),(195,124),(190,124),(190,116)]: p(*q)
    rc(640,500); esc(); wait(0.6)
def a5():
    cm(PICT); pc(1231,157, after=0.6); esc()
    move(640,500); cmd('osr'); p(315,125); cmd('18,270,90'); p(240,125); cmd('18,90,270'); esc()
def a6():
    cm((200,120,960,540)); pc(1171,157, after=1.0)
    for yy in (143,107):
        ax,ay=S(240,yy); move(ax+3,ay+2); wait(0.5); key('a'); bx,by=S(315,yy); move(bx-3,by+2); wait(0.5); key('a'); rc(640,500)
    esc()
def a7():
    cm(PICT); move(640,500); cmd('ksr'); p(240,125); cmd('6'); p(315,125); cmd('7'); esc(); wait(0.5)

def b1():
    cm(WHOLE); pc(1171,577, after=1.5) if False else (move(640,360), cmd('3d', 1.5)); wait(0.5); cm(PROMPT); move(300,560); cmd('rp3', 1.2)
def b2():
    cm((0,100,960,540)); move(239,255); wait(0.3); key('f', after=0.8); pc(239,255, after=0.8); pc(190,255, after=0.8); key('Return', after=1.0)
    cm(PROMPT); key('k'); typ('200,100'); key('Return'); typ('210,100'); key('Return', after=1.5)
def b3():
    cm(WHOLE); rc(640,360, after=1.0); move(640,500); cmd('piz', 1.0); cmd('zau', 2.0); wait(1.0)
def b4():
    cm(WHOLE); move(640,360); cmd('3di', 1.5); cm((320,150,768,432))
    typ('10'); key('Tab'); typ('24'); key('Tab'); typ('2'); pc(488,552, after=1.2)
    cm(WHOLE); pc(353,200, after=1.2)
def b5():
    cm(WHOLE)
    for i,q in enumerate(['-12,30,0','-12,-30,0','-12,0,30','-12,0,-30']):
        key('k', after=0.3); typ(q, per=3); key('Return', after=0.8)
        if i<3: key('plus'); key('Return', after=0.8)
    rc(640,360, after=2.0); esc(2); move(640,500); cmd('zau', 2.0); wait(1.0)

def c1():
    cm(WHOLE); move(640,360); cmd('vlo', 1.5); cm((320,60,768,432)); wait(3)
def c2():
    cm((320,60,768,432))
    typ('1'); key('Tab'); typ('0'); key('Tab'); typ('1'); key('Tab')
    pc(752,318); typ('1000'); key('Tab'); typ('0'); key('Tab'); typ('125000000'); key('Tab')
    pc(512,470, after=0.8); pc(756,470, after=1.0)
def c3():
    cm((320,200,768,432)); pc(588,630, after=1.2); cm((400,420,480,270)); wait(2)
def c4():
    cm(WHOLE); esc(); move(640,360); cmd('3d', 1.0); cm((0,0,960,540)); pc(388,18, after=0.8); pc(388,150, after=1.5); wait(0.8); pc(244,120, after=1.5)
def c5():
    cm((0,0,960,540))
    for i in range(5): pc(244,360, after=0.2)
    pc(151,327, after=0.8); wait(1.0); pc(144,434, after=1.5)
    cm(WHOLE); key('k', after=0.3); typ('-5,0,0', per=3); key('Return', after=1.0); rc(640,360, after=1.5); esc(2)
    move(640,500); cmd('zau', 2.0); wait(0.5)

def d0():                                 # not filmed: repaint the 2D sheet and fit it
    esc(2); shell('y 2d','w 1'); restore(); shell('y zau','w 1','y 3d','w 1')
def d1():
    cm(PROMPT); move(300,560); cmd('ep3', 1.5); cm((200,100,960,540))
    move(600,220); wait(0.3); key('f', after=2.5); pc(700,219, after=2.0)

pass
if __name__ == '__main__':
    for name in sys.argv[1:]:
        say(name, globals()[name])

def d2():
    cm((200,100,960,540)); pc(700,160, after=1.0); pc(408,316, after=0.8); pc(1009,308, after=0.8); key('Return', after=1.2)
    cm(PROMPT); key('k'); typ('240,125'); key('Return', after=1.0); typ('4'); key('Return', after=2.0); cm(WHOLE)

def d3():
    cm(WHOLE); key('v', after=0.6); typ('-90'); key('Return', after=1.2)
    key('k', after=0.3); typ('-11,0,0', per=3); key('Return', after=1.5)
    key('plus'); key('Return'); key('k', after=0.3); typ('15,0,0', per=3); key('Return', after=1.5)
    rc(640,360, after=2.0); esc(2); move(640,500); cmd('zau', 2.0); wait(0.8)

def d4():
    cm((0,0,960,540)); pc(388,18, after=0.8); pc(388,44, after=1.5); wait(0.8); pc(752,120, after=1.5)

def d5():
    cm((0,0,960,540)); pc(107,303, after=1.0)

def d6():
    cm((0,0,960,540)); pc(216,183, after=0.8); pc(143,386, after=1.5); cm(WHOLE)
    key('v', after=0.6); typ('90'); key('Return', after=1.2)
    key('k', after=0.3); typ('-15,0,0', per=3); key('Return', after=1.5); rc(640,360, after=2.0)
def d7():
    esc(2); cm((0,0,960,540)); pc(388,18, after=0.8); pc(388,98, after=2.0)

def d8():
    cm((0,0,960,540)); pc(248,124, after=1.5)

def d9():
    cm((0,0,960,540)); pc(126,306, after=0.8); pc(144,390, after=1.5); cm(WHOLE)
    key('v', after=0.6); typ('90'); key('Return', after=1.0); key('k', after=0.3); typ('15,0,0', per=3); key('Return', after=1.2); rc(640,360, after=1.5)
def d10():
    esc(2); move(640,360); cmd('3hr', 1.5); cm((160,90,960,540)); typ('12'); key('Tab'); typ('22'); key('Tab'); typ('36'); key('Return'); key('Return', after=1.5)
    cm(WHOLE); key('k', after=0.3); typ('0,0,54', per=3); key('Return', after=1.2); rc(640,360, after=1.5); esc(2); move(640,500); cmd('zau', 2.0)
def e1():
    cm(WHOLE); move(640,500); cmd('plb', 1.0); cmd('zau', 2.0); wait(2.0)
def e2():
    move(640,360); cmd('e32', 1.5); wait(0.5)

def e3():
    cm(WHOLE); pc(502,192, after=0.8); pc(692,620, after=1.5); key('a', after=0.8); rc(640,360, after=1.5); key('Return', after=2.0)
