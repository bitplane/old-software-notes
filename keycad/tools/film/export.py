"""after a fresh start: load DIAL.KCF, picture it, export the other formats"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kc import *
def box(name):
    sl(1.2); key('f'); typ(name); key('Return'); sl(.5); click(297, 232, dur=.3); sl(2.5)
def clear(): esc(5); move(300, 250, .2)
typ('keycad'); key('Return'); sl(5); shot('x0')
pos[:] = [96, 34]; click(45, 49, dur=.4); pos[:] = [376, 76]; box('DIAL'); clear()
# the lettering uses the second font, which has to be loaded again
def imp_font():
    key('f', 't'); sl(1); key('i'); sl(1.2); pos[:] = [216, 91]
    for i in range(6): click(214, 180, dur=.2)
    click(285, 174, dur=.3); sl(1.2); key('f'); typ('ROMAN'); key('Return'); sl(.5); click(297, 232, dur=.3); sl(2); clear()
imp_font()
def black():
    key('o', 'c'); sl(1); key('s'); sl(1.2); pos[:] = [473, 147]; click(299, 147, dur=.3); click(180, 105, dur=.3); click(463, 147, dur=.3); sl(1); clear()
black(); key('v', 'r'); sl(2); move(620, 440, .3); sl(1); shot('DIAL_reopened')
def export(row, scroll=0):
    move(300, 250, .2); key('f', 't'); sl(1); key('e'); sl(1.2); pos[:] = [216, 91]
    for i in range(scroll): click(214, 180, dur=.2)
    click(285, row, dur=.3)
def window():                      # the two corners of a clip window: the whole drawing area
    sl(1); click(2, 16, dur=.4); sl(.6); click(520, 432, dur=.4); sl(3)
export(120); box('DIAL'); clear()
export(174); box('DIAL'); clear()
export(147); box('DIAL'); key('c'); sl(1.5); shot('x_pcx'); window(); shot('x_pcx2'); clear()
export(174, 1); box('DIAL'); shot('x_wpg'); window(); shot('x_wpg2'); clear()
export(160); box('DIAL'); shot('x_bin'); window(); clear()
# HPGL: set the device to the HP7470 and the output to a file, then plot
key('f', 'c'); sl(1); shot('x_cfg1'); key('d'); sl(1.5); shot('x_cfg2')
