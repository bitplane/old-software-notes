"""The whole drawing, beat by beat. REHEARSE=1 gives one still per line in sh/."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

def S(x, y): return (round(598 + 11.75 * x), round(280 - 11.75 * y))
def icon(x, y, after=0.6): click(x, y, after=after, hold=False)
def back(n=3):
    if not 300 < pos[0] < 1100 or pos[1] < 200: move(860, 420)
    for i in range(n):
        xdo('mousedown', 3); xdo('mouseup', 3); add(settle(0.25, 0.35), 4)
def field(x, y, v):
    click(x, y, after=0.2, hold=False); xdo('key', 'End'); xdo('key', 'shift+Home'); add(settle(0.15, 0.3), 2); typ(v, per=2, after=0.2)
def put(x, y, at=None, after=0.6):
    click(*S(*(at or (x, y))), after=after, hold=False)
def pt(x, y, fy=109, hold=False):
    field(180, fy, '%g' % x); field(180, fy + 18, '%g' % y); click(*S(x, y), after=0.6, hold=hold)

# snap buttons
FREE, ENDS, CENTRE, INTER, XY = (17,112), (17,144), (49,144), (49,176), (49,240)
def cam_(c): camera(*c)
WHOLE, TOP, WORK = (0,0,1280,720), (0,90,960,540), (0,72,1152,648)
LAYERS, DLG = (320,48,960,540), (320,222,640,360)

def layer(name, colour, width, style):
    camera(*LAYERS); icon(1179,129, after=1.0); camera(*DLG)
    click(517,384, after=0.3, hold=False); xdo('key','End'); xdo('key','shift+Home'); add(settle(0.2,0.3), 2); typ(name)
    for x, n in ((628, colour), (708, width), (788, style)):
        click(x,383, after=0.4, hold=False)
        xdo('key', 'Home'); [xdo('key', 'Down') for i in range(n)]; add(settle(0.2,0.3), 8); xdo('key', 'Return'); add(settle(0.3,0.4), 5)
    click(556,439, after=0.8, hold=False); camera(*LAYERS); wait(0.4)

# ---- start-up, not filmed
icon(218,83, after=1.5)          # zoom to page
events.clear(); saved.clear()
if not REHEARSE:
    grab().save(OUT + '/start.png')
pos[:] = [640, 400]

def b02b():
    move(17,112); wait(0.6); move(49,240); wait(0.6); move(1197,200); wait(0.8); move(1180,129)
say('b02b', b02b)
def b03(): layer('center', 12, 0, 3)
say('b03', b03)
def b04():
    layer('iron', 0, 2, 0); layer('ice', 9, 1, 0)
    camera(*LAYERS)
say('b04', b04)
def b05():
    camera(*WHOLE); click(1180,156, after=0.6, hold=False); wait(0.3)     # the center layer
    camera(*TOP); icon(49,112); icon(17,112); icon(*XY)
    pt(-8.95, 6.27)
say('b05', b05)
def b05b():
    camera(*WHOLE); wait(0.3); pt(9.83, -6.88); back(); 
say('b05b', b05b)
def b06():
    camera(*TOP); icon(17,144); icon(49,112); icon(*XY)
    pt(9.83,-6.88); pt(13.05,-15.16); pt(6.63,-21.31, hold=True); back()
say('b06', b06)
def b07():
    camera(*WHOLE); click(1180,200, after=0.6, hold=False)     # iron
    camera(*TOP); icon(49,112); icon(49,176); field(180,110,'0.5')
    put(0.90, 0.36); put(-0.02, -0.96)
say('b07', b07)
def b07b():
    put(13.55, -15.3); put(12.5, -15.05, after=0.8); back()
    camera(280,150,640,360); wait(1)
say('b07b', b07b)
def b08():
    camera(*TOP); icon(49,144); icon(17,112); field(180,109,'2.5'); icon(*XY)
    pt(-11, 7.7, fy=132)
    field(180,109,'1.5'); click(*S(-11,7.7), after=0.7); back()
say('b08', b08)
def b09():
    camera(*TOP); icon(49,112); icon(17,112); icon(*XY)
    pt(6.72,-21.8); pt(5,-21.6); pt(6.54,-20.82); back()
    camera(560,380,384,216); wait(1.5)
say('b09', b09)
def b10():
    camera(*WHOLE); wait(1.0); camera(*WORK); icon(49,240); icon(49,144, after=0.9)
    if REHEARSE: grab().save(W + '/sh/r_sel.png')
    icon(49,112, after=0.9)          # select all
say('b10', b10)
def b10b():
    if REHEARSE: grab().save(W + '/sh/r_sel2.png')
    click(33,300, after=0.8); icon(*XY)
    pt(0, 0); field(180,109,'0'); field(180,127,'-10'); click(*S(0,-10), after=1.2)
    if REHEARSE: grab().save(W + '/sh/r_mir.png')
say('b10b', b10b)
def b11():
    camera(*DLG); wait(0.5); click(646,458, after=1.2, hold=False) if False else (xdo('key','Return'), add(settle(0.8,0.8), 8)); camera(*WORK); back(); icon(17,240); icon(17,112); back(); wait(0.3)
say('b11', b11)
open(W + '/tools/part2.py').read() and exec(open(W + '/tools/part2.py').read())
