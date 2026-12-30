#!/usr/bin/env python3
"""film.py [FROM [TO]] - plays the film's cues in the running Free_Dee session, in emulated time, paced by the voice lines.
Writes takes/NAME.json: where each cue and each key is in the recording (in recorded frames), and shots/CUE.png after each cue."""
from fd import *
import json, wave
from PIL import Image, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__))
TAKE = open(W + '/take').read().strip()[:-4] + '.json'
ORDER = [l.split(' | ')[0] for l in open(W + '/tools/script.txt') if l.strip()] 
ORDER = [c for c in ORDER if not c.startswith('01')] + ['out', '01a', '01b', '01c']
REF = dict(finished=(234,188), position=(258,98), variables=(158,84), selector=(266,50))
class Film(FD):
    def __init__(self):
        super().__init__(); self.log = []; self.t0 = 0
        self.deadline = time.time() + float(os.environ.get('LIMIT', '3000'))
    def see(self, name):
        x, y = REF[name]; r = Image.open(HERE + '/ref/%s.png' % name).convert('L')
        f = W + '/shots/_see.png'
        subprocess.run(['import','-display',DISP,'-window','root','-crop','%dx%d+%d+%d' % (*r.size, x, y),'+repage',f], check=True, timeout=60)
        h = ImageChops.difference(Image.open(f).convert('L'), r).histogram()
        return sum(h[100:]) < .03 * r.size[0] * r.size[1]
    def until(self, name, limit=60):
        end = self.frame() + limit * FPS
        while not self.see(name):
            if self.frame() > end: self.shot('LOST'); self.save_log(); sys.exit('never saw ' + name)
            self.frames(6)
        self.frames(12)
    def at(self, t):                       # seconds after the voice starts
        n = round(self.t0 + t * FPS)
        if self.frame() < n: self.wait_frame(n)
    def open(self, item, name): self.menu(item, after=.1); self.until(name)
    def setpos(self, x=None, y=None, z=None, gap=.07):
        self.open('Position', 'position')
        for i, v in enumerate((x, y, z)):
            if i: self.key('Tab', .12)
            if v is not None: self.field(str(v), gap)
        self.wait(.25); self.click(395, 289); self.wait(.7)
    def cont(self): self.click(255, 289); self.wait(.6)
    def save_log(self): json.dump(dict(cues=cues, keys=self.log), open(TAKE, 'w'), indent=0)
cues = {}
h = None
def resume(name, x, y, z, view='e'):       # a fresh session: load the saved model and put settings and cursor back (not in the film)
    h.wait_frame(71 * 9); h.home(); h.move(330, 250, .5)
    h.open('Load', 'selector'); h.type(name, .16); h.shot('typed'); h.key('Return', 16)
    h.open('Variables', 'variables'); h.key('Tab', .3); h.field('36', .2); h.key('Tab', .3); h.field('15', .2); h.click(220, 316); h.wait(.8)
    h.key(view, 1); h.setpos(x, y, z); h.shot('resumed'); h.save_log()
def c02a():
    h.at(1); h.move(40, 72, 1.0); h.at(3.6); h.move(95, 40, .8); h.move(95, 8, .25); h.wait(.4); h.move(120, 27, .4); h.at(5.9); h.move(130, 43, .4)
    h.at(9.0); h.press(); h.wait(.6)
def c02b():
    h.at(.4); h.move(340, 215, 1.0); h.at(2.4); h.keys('4*Up 4*Right 4*Down 4*Left', .1)
def c02c():
    h.at(.2); h.open('Variables', 'variables'); h.at(4.2); h.key('Tab', .3); h.field('36', .2); h.at(9.4); h.key('Tab', .3); h.field('15', .2); h.at(11.6); h.click(220, 316); h.wait(.5)
def c02d():
    h.at(.1); h.open('Position', 'position'); h.at(3.6); h.field('216', .12); h.at(5.0); h.key('Tab', .15); h.field('176', .12); h.at(6.4); h.key('Tab', .15); h.field('100', .12)
    h.at(11); h.click(395, 289); h.wait(.7)
def c03a():
    h.at(.3); h.key('Home', .4); h.at(8.0); h.menu('List', after=.7); h.at(11.2); h.click(108, 249); h.wait(.5)
def c03b():
    h.move(480, 330, .9); h.at(.6); h.key('Insert'); h.at(3.1); h.keys('9*Down', .1); h.at(5.6); h.key('Insert', .3)
def c03c():
    h.at(.1); h.key('p', .5); h.at(1.4); h.keys('8*Left', .06); h.keys('3*Up', .1); h.at(5.0); h.key('Insert'); h.at(5.9); h.keys('8*Right 3*Up', .06); h.at(8.2); h.key('Insert')
    h.at(9.0); h.keys('6*Down', .09); h.key('Insert')
def c03d():
    h.at(.1); h.key('e', .5); h.at(1.4); h.keys('9*Up', .08); h.at(3.7); h.key('Insert')
def c04a(): h.at(6.6); h.key('y', .3)
def c04b():
    h.at(.1); h.key('m'); h.at(1.4); h.keys('2*Down', .3); h.at(2.8); h.key('m'); h.at(6.0); h.keys('2*Up', .3)
def c04c():
    h.at(.1); h.key('i', .3); h.at(4.2); h.field('13', .25); h.at(5.6); h.move(260, 250, .4); h.click(195, 228); h.save_run = h.frame()
def c05a(): h.at(.8); h.move(440, 330, 1)
def c05b(): pass
def c05c(): h.until('finished')
def c05d():
    h.at(5.6); h.click(372, 223); h.until('selector'); h.type('WINDER.CML', .1); h.wait(.4); h.key('Return', .8)
def c06a():
    h.at(.1); h.key('p', .5); h.setpos(184, 20, 112); h.key('Home', .4); h.key('Left', .4); h.key('o', .8)
def c06b():
    h.at(.1); h.keys('Right e', .3); h.keys('39*Up', .0); h.key('Insert', .3); h.keys('2*Left Insert', .15); h.keys('39*Down', .0); h.key('Insert', .3)
def c06c():
    h.at(.1); h.key('p', .5); h.setpos(220, 20, 112); h.key('Home', .4); h.keys('10*Left', .05); h.key('o', 1.2)
def mouse_mode():
    h.menu('DrawMouse', after=.5)
def c06d():
    h.at(1.8); mouse_mode(); h.move(184, 83, .8); h.raw('Shift_L', 1); h.log.append((h.frame(), 'key', 'Shift')); h.frames(30); h.press(); h.frames(25); h.raw('Shift_L', 0); h.frames(8)
    for x, y in ((434, 83), (434, 289), (184, 289), (184, 83)): h.click(x, y, t=.75, rest=.12); h.wait(.2)
def c07a():
    mouse_mode(); h.keys('10*Right', .02); h.at(4.4); h.menu('Begin', after=.6)
def c07b():
    h.at(.1); h.key('e', .3); h.menu('CopyBlock', after=.3); h.keys('30*Up', .02); h.at(6.0); h.key('Shift_L+F10', .6); h.key('Shift_L+F10', .9); h.key('F7', .4)
def c08a():
    h.at(.1); h.keys('p 3*Down Left e', .15); h.wait(.2); h.keys('2*Down', .2); h.menu('Nearest', after=.8); h.at(8.0); h.open('Position', 'position'); h.move(300, 212, .6); h.wait(1.2)
def c08b():
    h.cont(); h.keys('20*Down', .06); h.menu('Nearest', after=.7); h.open('Position', 'position'); h.move(300, 212, .6); h.wait(1.2)
def c08c():
    h.at(1.0); h.cont(); h.move(405, 145, .8); h.at(3.2); h.move(405, 282, 1.5)
def c08d():
    h.at(1); h.move(405, 220, 1); h.at(4.6); h.move(390, 172, .6)
def c09a():
    h.at(.1); h.open('Save', 'selector'); h.at(2.0); h.type('C', .7); h.type('HOIR.ASC', .2); h.shot('typed_asc'); h.at(7.0); h.key('Return', .8)
def c09b(): h.at(.6); h.menu('Perspective', look=.5, after=.6)
def c09c():
    h.at(.1); h.open('Variables', 'variables'); h.key('Tab', .2); h.field('12', .15); h.click(220, 316); h.wait(.4)
    h.menu('List', after=.6); h.click(108, 249); h.wait(.4); h.key('y', .5); h.key('i', .3); h.wait(.8); h.field('29', .15); h.click(195, 228); h.move(500, 330, .8)
def c09d(): h.until('finished', 90)
def c09e(): h.click(275, 223); h.wait(.2); h.move(520, 330, .5); h.key('p', .5)
def c10a(): h.at(2.0); h.key('e', .5); h.at(6); h.move(560, 345, 1)
def out():                                  # not in the film: the second format, then the turning stair for the opening
    h.key('v', 1); h.menu('Editable'); h.open('Save', 'selector'); h.type('C', .7); h.type('HOIR.DEE', .2); h.shot('typed_dee'); h.key('Return', 14); h.shot('saved_dee'); h.menu('Editable')
    h.key('v', 1); h.menu('List', after=.6); h.click(108, 249); h.wait(.4); h.key('y', .5); h.key('i', .3); h.wait(.8); h.field('70', .15); h.click(195, 228); h.move(500, 330, .8); h.wait(1)
def c01a(): h.at(3); h.move(400, 300, 1)
def c01b(): h.at(4); h.move(440, 200, 1.2)
def c01c(): pass
ITEM['DrawMouse'] = ('Cursor', 10)
if __name__ == '__main__':
    h = Film()
    if os.path.exists(TAKE):
        o = json.load(open(TAKE)); cues.update(o['cues']); h.log = o['keys']
    if len(sys.argv) > 1 and sys.argv[1] == 'resume':     # film.py resume NAME.ASC X Y Z [e|p]
        resume(*sys.argv[2:]); sys.exit()
    a = ORDER.index(sys.argv[1]) if len(sys.argv) > 1 else 0
    b = ORDER.index(sys.argv[2]) if len(sys.argv) > 2 else len(ORDER) - 1
    if a == 0 and not cues: h.wait_frame(71 * 9); h.home(); h.move(330, 250, .5)
    for c in ORDER[a:b + 1]:
        if c == 'out': out(); h.save_log(); continue
        with wave.open('%s/voice/%s.wav' % (W, c)) as v: L = v.getnframes() / v.getframerate()
        f0 = h.frame(); h.t0 = f0 + .3 * FPS
        globals()['c' + c]()
        h.at(L + .5); cues[c] = [f0, h.frame(), L]; h.shot('c' + c); h.save_log()
        print(c, f0, h.frame(), 'voice %.1f took %.1f' % (L, (h.frame() - f0) / FPS), flush=True)
