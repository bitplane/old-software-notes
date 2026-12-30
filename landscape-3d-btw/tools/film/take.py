"""The whole drawing as one take. take.py [rehearse] - inside tools/box, program open with an empty plan.
Writes take.log: host time of every line start and camera cue."""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from g import *
REH = 'rehearse' in sys.argv
dur = json.load(open(W + '/voice/dur.json'))
log = open(W + ('/reh.log' if REH else '/take.log'), 'w')
cur = [None, 0.0]
def note(k, v): log.write('%.3f\t%s\t%s\n' % (time.time(), k, v)); log.flush()
def cam(n): note('cam', n)
def done():
    """let the line being spoken finish"""
    if cur[0]:
        left = cur[1] + dur[cur[0]] + .35 - time.time()
        if left > 0 and not REH: sl(left)
        if REH: sl(.5); shot('r_' + cur[0])
        cur[0] = None
def say(k): done(); cur[0] = k; cur[1] = time.time(); note('say', k)
TABS = dict(house=223, trees=246, shrubs=269, plants=292, project=315, struct=338, other=384)
def tab(n): click(147, TABS[n])
def rest(x=700, y=545): move(x, y)

home(); move(400, 300, .2); time.sleep(1.0); note('start', '')
# yard size
cam('full'); say('size')
click(163, 31, dur=.8); sl(.7); cam('sizebox'); click(205, 50, dur=.5); sl(1.0)
typ('60', .25); sl(.3); key('Tab'); sl(.3); typ('80', .25); sl(.8); click(347, 346); sl(1.2)
click(361, 348, dur=.6); sl(.8)
# lawn
say('lawn'); cam('work'); tab('plants'); sl(.5); click(101, 250); sl(.4)
drag(214, 178, 643, 500, dur=.8, dur2=1.8); sl(.8)
# house
say('house'); tab('house'); sl(.5); click(50, 207); sl(.4); drag(461, 274, 601, 414, dur=.9, dur2=2.0); sl(.8)
say('door'); click(101, 250); sl(.3); click(463, 350, dur=.8); sl(.7); click(50, 250); sl(.3); click(463, 305, dur=.8); sl(.7)
say('patio'); cam('work'); tab('project'); sl(.4); click(101, 207); sl(.3); drag(375, 306, 461, 403, dur=.8, dur2=1.4); sl(.5)
say('table'); tab('other'); sl(.4); click(101, 250); sl(.3); click(418, 352, dur=.9); sl(.6); cam('patio'); sl(1.2)
# shadows, no tree yet
say('sun'); cam('full'); click(104, 158, dur=1.0); sl(1.0)
say('date'); cam('sbox'); dbl(115, 63); sl(.3); typ('7/15/26', .2); sl(.6); dbl(100, 87); sl(.3); typ('6:00 PM', .2); sl(.5); key('Tab'); sl(1.0)
say('bare'); cam('yard'); rest(418, 380); sl(3.0); move(700, 370, 1.5); sl(1.0)
done(); cam('sbox'); click(52, 325); sl(.8)
# find a tree
say('pick'); cam('full'); click(66, 158, dur=1.0); sl(1.2); cam('dlg'); click(510, 262, dur=1.0); sl(1.0)
say('attr'); key('t'); sl(.8); click(378, 304, dur=.7); sl(.7); key('s'); sl(.8); click(295, 333, dur=.6); sl(.9); click(183, 384, dur=.7); sl(2.0)
say('result'); cam('full'); sl(.6); click(200, 138, dur=.8); sl(.3); key('k'); sl(1.0); cam('restext'); rest(560, 345); sl(5.0); move(470, 440, 1.2)
done(); cam('full'); click(184, 505); sl(1.0)
say('plant'); cam('work'); rest(300, 330); sl(2.6); click(300, 330); sl(1.2)
say('again'); cam('full'); click(104, 158, dur=.9); sl(.8); cam('sbox'); dbl(115, 63, .6); typ('7/15/26', .12); sl(.3); dbl(100, 87, .5); typ('6:00 PM', .12); sl(.3); key('Tab'); sl(1.0); cam('yard')
say('hit'); rest(418, 385); sl(2.0); cam('patio'); sl(2.0)
say('day'); cam('yard'); click(95, 171, dur=.9); t = time.time(); rest(150, 450)
sl(6.0 - (time.time() - t)); say('day2'); sl(12.5 - (time.time() - t)); say('day3'); sl(19.0 - (time.time() - t)); done(); sl(3.0); shot('anim_end')
cam('sbox'); click(140, 325); sl(1.0)
# the sapling
say('young'); cam('full'); dbl(300, 330, .9); sl(1.5); cam('insp'); dbl(220, 291); sl(.3); typ('4', .3); sl(1.0); click(335, 280, dur=.8); sl(1.5)
done(); click(184, 423); sl(.8)
say('small'); cam('yard'); rest(330, 260); sl(1.5)
say('growth'); cam('full'); click(143, 158, dur=.9); sl(1.0); dbl(123, 44); sl(.3); typ('12', .25); sl(.5); click(114, 83); sl(1.0)
say('grown'); cam('yard'); rest(450, 260); sl(2.5); done(); cam('full'); click(116, 122, dur=.8); sl(1.0)
say('back'); dbl(236, 250, .9); sl(1.2); cam('insp'); click(335, 254, dur=.9); sl(1.2); click(184, 423); sl(.8); cam('work')
# the rest of the yard
say('shrubs'); tab('shrubs'); sl(.4); dbl(101, 207); sl(.6)
for sx in (478, 512, 546, 580): click(sx, 432, dur=.5); sl(.45)
click(101, 207); sl(.5)
say('fence'); tab('project'); sl(.4); click(50, 293); sl(.3); drag(224, 189, 636, 189, dur=.8, dur2=1.7); sl(.4)
say('walk'); click(50, 250); sl(.3); drag(394, 403, 416, 499, dur=.8, dur2=1.0); sl(.4)
say('money'); cam('full'); click(27, 158, dur=1.0); sl(.5); cam('est'); shot('est1'); sl(2.0); done()
say('money2'); cam('estlow'); click(686, 480, dur=.8); sl(2.0); shot('est2'); click(); sl(1.5); shot('est3')
done(); key('Return'); sl(1.5)
# three dimensions
say('view'); click(27, 110, dur=1.0); sl(2.5); cam('v3d'); click(113, 110, dur=.7); sl(2.0); click(86, 233, dur=.6); sl(1.0)
say('view2'); click(36, 283, dur=.6); sl(3.5); click(140, 283, dur=.6); sl(2.5); click(140, 283, dur=.4); sl(2.5); click(36, 283, dur=.6); sl(1.5)
done()
say('save'); cam('full'); click(23, 31, dur=1.0); sl(.6); click(60, 109, dur=.6); sl(1.5)
cam('dlg'); typ('supper', .2); sl(.8); key('Return'); sl(2.0)
say('end'); cam('big3d'); rest(740, 560); sl(2.0); done(); sl(2.0)
note('end', '')
