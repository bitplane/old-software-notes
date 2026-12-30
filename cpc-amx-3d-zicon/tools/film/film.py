"""The film: cues = (name, words, steps, zoom).  python3 film.py steps lengths.json > steps.txt ; python3 film.py voice OUTDIR"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import *
CUES = []
FULL = (320, 100, 1.0)          # centre in program pixels (640 x 200, y down), enlargement
def cue(name, words, steps, z=FULL): CUES.append((name, words, steps, z))
BUSY = ['W .3', 'SP 12', 'IDLE', 'SP 1', 'W .2']            # the machine is thinking: run it quick
DISK = ['W .3', 'SP 40', 'IDLE', 'SP 1', 'W .2']
def quick(s, k=1.8): return [f'SP {k}'] + [f'SP {k}' if x == 'SP 1' else x for x in s] + ['SP 1']
def save(name): return menu('disk', 1) + ans(name, .5) + DISK
def load2(a, b, w=7): return menu('disk', 2) + (['W .33', 'FLUSH', 'W .13', 'FLUSH', 'W .1'] if w > 7 else []) + ans(a, .4) + ['SP 40', f'W {w}', 'SP 1'] + ans(b, .4) + DISK
def A(t): return [f'AT {t}']
FINE = 6
cue('intro', "The feed store wants a barn on its roof for Christmas. Not a whole barn. Just the edges of one, in steel rod, strung with light bulbs, so folks can see it from the highway.",
    ['SP 1', 'W 1.2', 'N run"zicon', 'W .6', 'K Return', 'W 1', 'SP 6', 'W 18', 'SP 1'], (320, 100, 1.0))
cue('name', "This is A M X three D Zicon, for the Amstrad C P C, from nineteen eighty six. It draws in wire, and nothing but wire. Well, so do I.",
    ['AT 7', 'K Space', 'SP 30', 'W 24', 'IDLE', 'SP 1', 'P 300 230', 'W .3'])
cue('tour', "You work it with a mouse that has three buttons. Execute, Move, and Cancel. The pictures along the bottom turn a thing, and shift it. The menus are up top.",
    ['AT 4.8', 'P 40 34', 'W .2', 'P 250 34 1.6', 'W .2', 'P 380 34 .9', 'W .3', 'P 380 360 .9', 'W .1', 'P 580 360 1.2'])
cue('sketch', "I'll start with the end wall of the barn. Utilities, and Sketch.", A(1.6) + menu('util', 1, .6, .7), (400, 62, 1.7))
B = BARN
cue('wall', "Move sets the pencil down, there at the bottom corner. Then Execute draws a line to wherever you point. Straight up the wall. In for the steep part of the roof. In again, to the peak.",
    go(*B[0], 'm') + A(6.6) + go(*B[1]) + A(9.0) + go(*B[2]) + A(11.3) + go(*B[3]), (320, 108, 1.45))
cue('wall2', "Then the same thing down the other side. Along the ground, and home to where I started.", go(*B[4]) + go(*B[5]) + go(*B[6]) + A(4.0) + go(*B[0]), (320, 108, 1.45))
cue('zval', "Cancel says I'm through. Now it wants a Z value, and that's how deep to make it. I call every unit half an inch, so this wall is ninety inches wide. Two hundred gives me a hundred inches of barn.",
    A(.3) + ['X z', 'W .3'] + A(10.5) + ans(200, .3), (300, 84, 1.3))
cue('extrude', "And there's the far end, with a rod from every corner to its mate. I drew seven lines, and it did the rest.", ['W .3'] + BUSY + ['P 440 210'], (320, 108, 1.45))
cue('save', "Before I get clever, I save it. The box up in the corner is for the disk. Save one file, and I'll call it barn.",
    A(2.6) + menu('disk', 1, .4, .9) + A(6.6) + ans('barn', .5) + DISK, (300, 84, 1.3))
cue('bin', "Then into the trash can. It asks if I'm sure, and Move says yes. It's safe on the disk.", clear())
cue('door', "Next is the door. A barn with no door is just a loaf of bread.", A(.6) + menu('util', 1, .4), (400, 62, 1.7))
cue('door2', "Up, over, and down.", go(-30, -100, 'm') + go(-30, -30) + go(30, -30) + go(30, -100), (320, 118, 1.6))
cue('brace', "When I press Move, the pencil jumps and leaves no line. So I can put in the cross braces.",
    go(-30, -100, 'm') + go(30, -30) + go(-30, -30, 'm') + go(30, -100), (320, 130, 2.0))
cue('post', "And one short post, way over to the right. That's to hold up the roof of the silo. There isn't any silo yet. I'm thinking ahead.",
    go(150, 100, 'm') + go(150, 132), (400, 90, 1.4))
cue('flat', "No depth on this one. I just press return, and it stays flat. Save that as door, and clear it off.",
    ['X z', 'W .3'] + A(2.6) + ['FLUSH', 'K Return'] + BUSY + quick(save('door') + clear()), (320, 85, 1.22))
cue('load', "Now here's the part I like. Load two files. Barn, and door.", A(1.4) + quick(load2('barn', 'door'), 1.4), (300, 85, 1.22))
cue('inside', "Well, that's no good. The door's standing in the middle of the barn. But each one has a number down here. I press one, and now only the barn listens.",
    A(1.0) + ['P 350 130'] + A(6.2) + icon('one', .3) + ['IDLE'], (400, 125, 1.4))
cue('turn', "There's no button to push it back. So I turn it sideways. Two clicks, forty-five degrees apiece.",
    A(2.0) + icon('turnL', .3) + BUSY + ['P %d 24' % IC['turnL'], 'W .2', 'B x'] + BUSY, (300, 118, 1.25))
cue('slide', "Slide it over, fifty and fifty. Then turn it front again.",
    icon('right', .3) + BUSY + ['P %d 24' % IC['right'], 'B x'] + BUSY + icon('turnR', .3) + BUSY + ['P %d 24' % IC['turnR'], 'B x'] + BUSY, (300, 118, 1.25))
cue('front', "The door never moved. The barn did. Now the door's out front, where a door belongs.", ['P 420 200'], (320, 108, 1.5))
cue('pair', "Save the two of them together, and they're one thing from here on. I'll call it yard.", quick(save('yard') + clear()), (300, 85, 1.22))
cue('tube', "The silo I don't have to draw at all. Utilities, and Tube Maker.", A(1.5) + menu('util', 0, .5, .7), (400, 62, 1.7))
cue('tube2', "Six sides. Two levels, a bottom and a top. Side size, fifty-two. And two hundred tall.",
    A(.2) + ans(6, .2) + A(1.6) + ans(2, .2) + A(4.4) + ans(52, .2) + A(6.4) + ans(200, .2) + BUSY, (170, 60, 1.8))
cue('stand', "You're looking down it like a stovepipe. Two clicks on the first arrow stands it up.",
    ['P 420 210'] + A(2.6) + icon('tipA', .3) + BUSY + ['P %d 24' % IC['tipA'], 'B x'] + BUSY, (300, 101, 1.08))
cue('silo', "Save silo, and clear it.", quick(save('silo') + clear()), (300, 85, 1.22))
cue('load3', "And load two again. The yard, and the silo.", quick(load2('yard', 'silo', 18), 1.6), (300, 85, 1.22))
cue('move', "It lands in the middle, same as before. Press two, so only the silo moves. Then over, fifty at a time. One. Two. Three. Right under its post.",
    A(2.2) + icon('two', .3) + ['IDLE'] + A(6.8) + icon('right', .2) + BUSY + ['P %d 24' % IC['right'], 'B x'] + BUSY + ['P %d 24' % IC['right'], 'B x'] + BUSY, (400, 112, 1.25))
cue('both', "Press one, and they're both awake.", [x if x != 'B x' else 'B x 3' for x in icon('one', .3)] + ['IDLE'], (400, 112, 1.25))
R = [(105,100),(122.7,96.3),(132.7,104),(166,96.3),(179.5,104),(195,100)]; TOP = (150, 132)
R = [(round(x), round(y)) for x, y in R]
cue('edit', "Now it needs a roof. Utilities, and then Edit. Execute adds lines.", A(1.2) + menu('util', 3, .6, .7) + A(4.2) + ['FLUSH', 'B x', 'W .4', 'IDLE'], (340, 85, 1.22))
cue('pick', "A little square rides along with the pointer. Get a corner inside of it, and press Move. Then the top of the post, and Move again. And there's a rod.",
    A(1.0) + at(R[5][0]+5, R[5][1]-5) + A(4.4) + pick(*R[5]) + A(7.4) + pick(*TOP), (470, 65, 2.6))
cue('pick2', "Same again for the rest. Six corners, six rods.", pick(*R[0]) + pick(*TOP) + ['SP 1.6'] + sum([pick(*R[i], w=.6) + pick(*TOP, w=.6) for i in (4, 1)], []) + ['SP 1'], (470, 65, 2.6))
cue('pick3', "", ['SP 2'] + sum([pick(*R[i], w=.6) + pick(*TOP, w=.6) for i in (3, 2)], []) + ['W 1.6', 'SP 1', 'FLUSH', 'B z 9', 'W .5'], (470, 65, 2.6))
cue('added', "Cancel when you're done. Lines added, six. It counts better than I do.", ['W 2.5', 'FLUSH', 'B m'] + BUSY, (320, 85, 1.22))
cue('centre', "The cross hair puts the whole works in the middle, so it'll turn about its own center.", A(.6) + icon('centre', .6) + A(2.2) + ['FLUSH', 'B x', 'W .4'] + BUSY, (320, 101, 1.08))
cue('rot', "Forty-five degrees is too big a step for looking at it. Status, Rot, and fifteen.", A(2.6) + menu('status', 4, .4, .8) + ans(15, .4) + BUSY, (310, 85, 1.22))
def turns(n, w): return icon(w, .1) + ['SP 2', 'IDLE', 'SP 1'] + sum([['P %d 24' % IC[w], 'B x', 'W .1', 'SP 2', 'IDLE', 'SP 1'] for _ in range(n-1)], [])
cue('round', "And around she goes. That's what you get for drawing in wire. You can walk clear around the thing before you've cut a single rod.", turns(8, 'turnR'), (320, 104, 1.1))
cue('round2', "", turns(19, 'turnR')[4:], (320, 104, 1.1))
cue('tip', "Tilt it a little, and back off a step or two. There. That's how it'll look from the hill.", A(.3) + icon('tipB', .2) + BUSY + icon('far', .1) + BUSY + ['P %d 24' % IC['far'], 'B x 4'] + BUSY + ['P 330 60'], (320, 100, 1.2))
cue('count', "Status keeps the count. Fifty-six lines. Five of those are extras, where I pressed twice, so I'll cut fifty-one rods.", A(.2) + menu('status', 5, .1, 5)[:4] + ['P 484 290 .5', 'W 1'], (320, 85, 1.22))
cue('end', "I'll save it, and that's my cutting list. That was the easy half. Somebody still has to carry it up a ladder.", ['P 484 200 .4', 'IDLE'] + save('roof') + ['P 600 70', 'W 1.5'], (320, 100, 1.0))
if __name__ == '__main__':
    if sys.argv[1] == 'steps':
        L = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}
        print('W 4')
        for i, (n, w, s, z) in enumerate(CUES):
            print(f'M {n}'); print('\n'.join(s)); 
            if n in L: print(f'AT {L[n] + .55:.2f}')
            print(f'S {i:02d}{n}')
    else:
        import subprocess
        for n, w, s, z in CUES:
            if w: print(n, end='\t', flush=True); subprocess.run(['~/oldcad-data/shared/voice/speak', f'{sys.argv[2]}/{n}.wav', w])
