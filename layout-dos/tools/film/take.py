#!/usr/bin/env python3
"""The whole film, cue by cue: what the narrator says and what is done meanwhile. take.py OUTDIR (inside tools/box)"""
import sys, os, time, subprocess, json, glob
sys.path.insert(0, os.path.dirname(__file__)); from tk import *

out = sys.argv[1]
plan = glob.glob(W + '/tools/blank.ly4')[0]
name = open(W + '/tools/blank.name').read().strip()
os.makedirs(W + '/hd/take', exist_ok=True)
for f in os.listdir(W + '/hd/take'): os.remove(os.path.join(W + '/hd/take', f))
import shutil
shutil.copy(W + '/hd/shop/LAYOUT.COM', W + '/hd/take/LAYOUT.COM'); shutil.copy(plan, W + '/hd/take/' + name + '.LY4')
subprocess.run(['bash', W + '/tools/rig.sh', 'stop'], timeout=30)
subprocess.run(['bash', W + '/tools/rig.sh', 'start', 'take'], check=True, timeout=120); time.sleep(6)
s = Session(out)
CUES = []
def cue(cid, text):
    def deco(fn): CUES.append((cid, text, fn)); return fn
    return deco
K, T, H = s.key, s.type, s.hold
def enter(text, per=.16, label=None):
    T(text, per); K('Return', .6)
def dele(n):
    for i in range(n): K('Delete', .06, 'Del', patience=3)

FULL = None
TOP = (0, 0, 1, .66); MID = (0, .1, 1, .9)

@cue('02-list', "This is Lay Out four point oh, for DOS, from nineteen ninety three. It draws a room as rectangles, and it keeps a list of what's in them. I've got a blank plan waiting, so I'll take number one, and its one sheet.")
def _():
    s.view(FULL); T('layout', .14); K('Return', 1.2); s.at(.66); enter('1', .8); s.at(.85); enter('1', .6)

@cue('03-title', "Everything here goes by letters. T for titles, then T again for the title of the plan. Typing lands right on top of the old words, so I hold down the delete key till the leftovers are gone. Then S, for the name of the sheet.")
def _():
    s.at(.08); K('t', 1.0); s.at(.3); K('t', .8); T('Farm Shop', .14); s.at(.6); dele(18); K('Return', .7)
    s.at(.84); K('s', .6); T('Main floor', .1); dele(6); K('Return', .6)

@cue('04-columns', "Every thing in the shop can carry six notes. I only want two, so I squeeze columns three through six down to one space apiece. That'll keep the list narrow later on.")
def _():
    s.at(.35)
    for n in '3456':
        K(n, .25); enter('1', .2); K('c', .2); K('Return', .25)

@cue('05-columns2', "Column one is the year I got it. Column two is what a new one would cost, and I make that a number column. The program spells number with two U's. I've done worse.")
def _():
    s.at(.02); K('1', .4); enter('8', .2); K('c', .4); T('Bought', .12); K('Return', .6)
    s.at(.34); K('2', .6); enter('10', .2); s.at(.55); H(1.2); K('n', .8); T('Replace $', .14); K('Return', .8); K('Escape', .5)

@cue('06-size', "Now the building. F for framework. The shop is twenty foot by fifteen. It wants whole numbers, so I work in inches. H, two hundred and forty across. V, a hundred and eighty deep.")
def _():
    s.at(.04); K('f', 1.0); s.at(.62); K('h', .7); enter('240', .3); s.at(.84); K('v', .7); enter('180', .3)

@cue('07-point', "Don't type a decimal point at these prompts. It'll take it, and hand you back something else entirely.")
def _():
    H(1.0)

@cue('08-doors', "Doors go on a wall. D, door one, B for the bottom wall, thirty inches in from the left, thirty six wide. That's the walk door. Door two is on the right wall, thirty six down, ninety six wide, for the mower and whatever else comes home broke.")
def _():
    s.at(.08); K('d', .7); K('1', .5); s.at(.2); K('b', .7); s.at(.27); enter('30', .25); s.at(.4); enter('36', .25)
    s.at(.56); K('d', .5); K('2', .4); K('r', .6); s.at(.67); enter('36', .25); s.at(.75); enter('96', .25)

@cue('09-windows', "Windows are done the same way. Two across the top wall, four foot apiece, and a short one on the left.")
def _():
    for n, wall, pos, size in (('1', 't', '24', '48'), ('2', 't', '150', '48'), ('3', 'l', '66', '36')):
        K('w', .25); K(n, .2); K(wall, .3); enter(pos, .1); enter(size, .1)

@cue('10-draw', "Enter gets me back out, and D draws it. Double lines for walls, a gap for each door, a dashed line for each window, and a tick every foot.")
def _():
    K('Return', .7); s.at(.2); K('d', 1.0); s.view(FULL); H(1.5)

@cue('11-bench', "Each piece in the shop is a block, and each block gets a letter. The bench I'll type in. C for contents, then A. N for the name. S for size, ninety six by thirty. P for position, six inches in, and flush with the top wall.")
def _():
    s.at(.02); K('Escape', .5); s.at(.3); K('c', .9); K('a', .9); s.at(.5); K('n', .5); T('Workbench', .12); K('Return', .5)
    s.at(.64); K('s', .5); enter('96', .25); enter('30', .25); s.at(.8); K('p', .5); enter('6', .25); enter('0', .25)

@cue('12-notes', "Then the two notes. One, bought in seventy nine. Two, two hundred and forty dollars to replace. Enter closes the block.")
def _():
    s.at(.15); K('1', .5); enter('1979', .2); s.at(.45); K('2', .5); enter('240', .2); s.at(.85); K('Return', 1.0)

def place(letter, u, v, w, h, secs=None):
    s.pick(letter); s.to(u, v, secs); H(.25); s.click(1, .5); s.to(u + w, v + h, secs); H(.25); s.click(3, .6); K('Return', .8)

@cue('13-mouse', "Typing is fine for one. For the rest I'd sooner point. Back out, D to draw, M for mouse, and the letter. I run the arrow to the corner and click the left button. Then down and across, and the right button sets the size.")
def _():
    s.at(.2); K('Return', .4); K('d', .8); s.at(.34); K('m', .8); s.at(.45); s.pick('b', .8)
    s.at(.55); s.to(108, 0, 1.6); H(.3); s.click(1, .8); s.at(.78); s.to(148, 20, 1.8); H(.4); s.click(3, 1.0)

@cue('14-numbers', "That's the tool chest. The numbers down the side follow the arrow, so I can stop right on the inch. Enter keeps it.")
def _():
    s.view((0, .0, .72, .62)); H(1.0); s.at(.8); K('Return', 1.0); s.view(FULL)

@cue('15-drill', "C is the drill press, over in the far corner under the window.")
def _():
    place('c', 204, 0, 24, 30)

@cue('16-saw', "D, the table saw. It sits out in the middle, lined up with the big door, so I can run a long board clean out through it.")
def _():
    place('d', 96, 66, 44, 36, 1.3)

@cue('17-comp', "E is the air compressor, hard against the left wall where I can't trip over it.")
def _():
    place('e', 0, 40, 20, 42)

@cue('18-welder', "F is the welder, down in this corner, clear of the big door.")
def _():
    place('f', 212, 154, 24, 20)

@cue('19-screen', "Sparks and sawdust don't get along. So G is a tin screen, four inches thick and four foot long. To the program it's just one more block.")
def _():
    s.at(.3); place('g', 192, 132, 4, 48, 1.3)

@cue('20-stove', "H is the stove. I for the lumber rack, along the bottom wall, past the walk door.")
def _():
    place('h', 0, 120, 26, 30, .8); s.at(.3); place('i', 78, 156, 96, 24, 1.0)

@cue('21-anvil', "J is the anvil, and it sits cattywampus, because that's how it sits. The middle button turns it. Thirty degrees, forty five, sixty, and around again. Them's all the angles there are.")
def _():
    s.view(FULL); s.pick('j', .6); s.to(150, 112); s.click(1, .5); s.to(180, 126); s.click(3, .6)
    s.at(.42); s.click(2, .8); s.click(2, .8); s.click(2, .8); s.at(.8); s.click(2, .6); s.click(2, .8); K('Return', 1.0)

@cue('22-label', "One more. A block with a place and no size is only a label. K goes just inside the big door, one click and no size.")
def _():
    s.at(.25); s.pick('k'); s.to(186, 82, 1.2); s.at(.75); s.click(1, .8); K('Return', .8)

@cue('23-names', "Now they need names. Escape, back to the menu, and then C, for contents. B is the tool chest. Eighty six, and nine hundred dollars.")
def _():
    K('Escape', .5); s.at(.2); K('Escape', .5); K('c', .9); H(.5)
    s.at(.52); item('b', 'Tool chest', '1986', '900', .12)

def item(letter, what, year, value, per=.07):
    K(letter, .45); K('n', .25); T(what, per, .15); K('Return', .3)
    if year:
        K('1', .2); T(year, per, .1); K('Return', .35); K('2', .2); T(value, per, .1); K('Return', .45)
    H(.5); K('Return', .35)

@cue('24-drill', "Drill press, eighty one, four hundred and twenty five.")
def _():
    item('c', 'Drill press', '1981', '425')

@cue('25-saw', "The table saw is from nineteen eighty four. Six hundred and fifty.")
def _():
    item('d', 'Table saw', '1984', '650')

@cue('26-comp', "Compressor, nineteen ninety, five seventy five.")
def _():
    item('e', 'Air compressor', '1990', '575')

@cue('27-welder', "The arc welder is a nineteen seventy seven. Four hundred and eighty, if they still made them that heavy.")
def _():
    item('f', 'Arc welder', '1977', '480')

@cue('28-screen', "The screen gets a name that starts with a star. That draws the box, and leaves it off the insurance list.")
def _():
    s.at(.15); item('g', '*screen', None, None, .16); H(1.0)

@cue('29-stove', "Wood stove, seventy two, three fifty.")
def _():
    item('h', 'Wood stove', '1972', '350')

@cue('30-rack', "Lumber rack, ninety one, a hundred and eighty.")
def _():
    item('i', 'Lumber rack', '1991', '180')

@cue('31-anvil', "The anvil was my granddad's. I'll put down eighteen ninety five, and three hundred dollars. You try and buy one.")
def _():
    item('j', 'Anvil', '1895', '300', .12)

@cue('32-keep', "And the label. K, N, keep clear.")
def _():
    item('k', 'Keep clear', None, None, .1); H(1.2)

@cue('33-look', "D again, and there's my shop. On the screen every block shows its letter. On paper it prints the names.")
def _():
    K('Return', .6); K('d', 1.0); H(1.5)

@cue('34-walk', "Walk door's open floor, the lumber is along the wall, and nothing sits in front of the big door but the letter K, which is there to tell me not to.")
def _():
    s.at(.1); s.view((0, .4, .72, 1)); H(3); s.at(.55); s.view((.28, .1, 1, .75)); H(3); s.at(.95); s.view(FULL)

@cue('35-grid', "T swaps the ticks for a grid, a line every foot. Handy for checking. The bench runs eight squares. T again for nothing at all, and once more to get my ticks back.")
def _():
    K('t', 1.0); s.at(.3); s.view((0, 0, .75, .55)); H(1.0); s.at(.62); s.view(FULL); K('t', 1.3); s.at(.85); K('t', 1.0)

@cue('36-csv', "Now the list. Out to the menu and press M. It writes the whole inventory out as a comma file, that a bookkeeping program can read.")
def _():
    K('Escape', .8); s.at(.3); K('m', 1.2); s.at(.6); K('Return', 1.5)

@cue('37-exit', "This program has no Save command. It saves on the way out. So I press Escape, and then the letter Y, for yes.")
def _():
    s.at(.45); K('Escape', 1.0); s.at(.75); K('y', 1.2)

@cue('38-type', "Here's what the insurance man gets. Every block with a name, the year I got it, and the price of a new one. That makes nine things. By my figuring it comes to forty one hundred dollars, and he's welcome to check me.")
def _():
    enter('cls', .06); T('type ' + name + '.CSV', .09); K('Return', 1.0); s.view((0, 0, .82, .9)); H(2.0)

@cue('39-reopen', "One last thing. I start it up again, and there's Farm Shop on the list. One for the plan, one for the sheet, D to draw. All still there.")
def _():
    s.view(FULL); enter('cls', .05); T('layout', .1); K('Return', 1.2); s.at(.38); H(.5); s.at(.58); enter('1', .4); s.at(.7); enter('1', .4); s.at(.8); K('d', 1.0)

@cue('40-end', "That's Lay Out. Rectangles are all that it draws, but a shop is mostly rectangles.")
def _():
    H(2.0)

only = None
for cid, text, fn in CUES:
    s.cue = cid; t0 = time.time(); fn(); print(cid, round(time.time() - t0, 1), flush=True)
    json.dump(dict(cues=[[c, t] for c, t, _ in CUES], log=s.log), open(out + '/log.json', 'w'))
    if cid in ('10-draw', '14-numbers', '22-label', '32-keep', '33-look', '34-walk', '36-csv', '38-type', '39-reopen'):
        s.settle(1.5).save(f'{out}/at-{cid}.png')
json.dump(dict(cues=[[c, t] for c, t, _ in CUES], log=s.log), open(out + '/log.json', 'w'))
subprocess.run(['bash', W + '/tools/rig.sh', 'stop'], timeout=30)
