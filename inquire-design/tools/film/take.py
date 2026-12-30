#!/usr/bin/env python3
"""The film, start to finish: a gatepost knob in Inquire Design 2.05. take.py [LOG]"""
import sys
import stage
from stage import *
FULL = (444, 250, 888)
BAR, STATUS = (330, 160, 560), (350, 350, 700)
def zoom(c, d=1.1): cam(*c, d)
O = (527, 258)                                  # where every new shape lands on the screen

for _ in range(60):
    dismiss()
    if x("search", "--onlyvisible", "--name", " Inquire Design$"): break
    time.sleep(1)
time.sleep(2); dismiss()
w = x("search", "--onlyvisible", "--name", " Inquire Design$").split()[-1]
for _ in range(2): x("windowsize", w, 890, 492); x("windowmove", w, 0, 20); time.sleep(1)
x("mousemove", *P); look(); cam(*FULL, .1); mark("start")

def start():
    say("This is Inquire Design, version two point oh five, for Windows, from nineteen ninety nine. It gives you plain solid shapes, and you stretch them and stack them together.")
    wait(1.0); move(560, 200, 1.4); part(.55); move(75, 230, 1.2); part(.8); move(75, 340, .9)
    say("It figures in meters till you tell it different. So the first stop is Preferences, and I set the unit to inches.")
    part(.3); click(27, 35); part(.5); click(60, 243, after=.2); window("Preferences"); look(); zoom((450, 270, 500))
    part(.72); click(585, 283); click(450, 405, after=.5); hush(.4); click(410, 459, after=.1); window("Preferences", False); look()
    zoom(FULL)
start(); mark("inches")

def whereis():
    a = grab()[100:475, 160:880]; yy, xx = np.where(a[:, :, 0].astype(int) > 60)
    return (round(xx.mean()) + 160, round(yy.mean()) + 100) if len(xx) else None

def bead():
    say("This button brings in a ready-made shape.")
    part(.2); tip(57, 368, .2)
    def talk():
        zoom((450, 256, 480))
        say("There's cones, cubes, cylinders, and a good many more. I'll start with a round ball, for the little button on the very top.")
        part(.1); move(300, 118, .6); part(.22); move(300, 230, .6); part(.34); move(300, 314, .6); part(.5)
    insert("ball", talk); zoom(FULL)
    say("It comes in thirty nine inches across, as big as a wash tub. I'll look at it square from the front.")
    part(.55); click(197, 35); click(207, 132, after=.3); click(338, 183, after=.4); mark("front")
    say("This button trades the viewing hand for the picking arrow. I click the ball, and it lights up red.")
    part(.15); hand(False); part(.62); pick(*O, after=.4)
    say("Now Scale. Whatever I type is the new size, in inches. One point two, all three ways.")
    part(.03); scalebar(89); zoom(BAR); part(.3); field(194, 99, "1.2"); part(.62); field(278, 99, "1.2"); part(.8); field(362, 99, "1.2")
    hush(.2); say("The green arrow takes it."); part(.1); accept(); zoom(FULL)
    say("Now it's a marble. So I take the hand back and pull in close, till I've got room for sixteen inches of work.")
    part(.3); hand(True); part(.5); drag(523, 290, 523, 368, 2, ctrl=True, dur=2.2)
    for _ in range(4):
        cx, cy = whereis(); dx, dy = 523 - cx, 254 - cy; print("bead off by", dx, dy)
        if abs(dx) + abs(dy) < 3: break
        drag(523, 390, 523 + dx, 390 + dy, 2, dur=.9)
    hush(.1); hand(False)
    say("Every new shape lands in that same spot in the middle. So the small parts go first, and get moved out of the way. The big ball goes in last.")
    part(.12); move(560, 340); move(O[0] + 14, O[1] + 10, .8); part(.6)
    if not lit(): pick(*O, after=.2)
    hush(.3)
    say("Then Move. Five point three inches up.")
    values(25, (None, "5.3", None))
    say("Properties is on the Edit menu. I give the piece a name and a color. Button, and yellow.")
    part(.05); click(67, 35); click(100, 175, after=.2); window("Selection properties"); look(); zoom((450, 262, 500)); part(.55); typed("Button", .16)
    click(591, 227, after=.3); part(.8); click(594, 312, after=.6); hush(.2); click(383, 445, after=.1); window("Selection properties", False); look(quiet=.6); zoom(FULL)
bead(); mark("bead")

def point():
    say("The point under it is a cone. It comes in laying on its side, and off to the right of middle. I'll take care of both.")
    insert("cone"); pick(O[0] + 30, O[1], after=.3)
    say("Rotate, ninety degrees around the Z, and it stands up on end.")
    part(.02); scalebar(57); zoom(BAR); part(.4); field(362, 99, CONE); accept()
    say("Scale it, move it up under the button, and make it green.")
    values(89, ("2.4", "3", "2.4")); values(25, ("-19.685", "4", None)); zoom(FULL); props("Point", 2, 0)
CONE = "90"
point(); mark("point")

def neck():
    say("The neck is a cylinder, short and stout. Three inches across and not quite two high. Stand it up the same way, and set it down below the middle.")
    insert("cyl"); pick(O[0] + 30, O[1], after=.2); zoom(BAR); values(57, (None, None, CONE)); values(89, ("3", "1.8", "3")); values(25, ("-19.685", "-3.6", None)); zoom(FULL); props("Neck", 3, 4)
neck(); mark("neck")

def ring():
    say("A good knob wants a bead around its neck. There's a shape for that down at the bottom of the list. They call it a taurus.")
    insert("ring"); pick(867, 358, after=.3)
    say("It comes in standing up like a wheel. Rotate, ninety degrees around the X, and it lays down flat.")
    part(.3); scalebar(57); zoom(BAR); part(.5); field(194, 99, "90"); hush(.1); accept()
    say("Scale it to go around the neck, move it down, and make it yellow.")
    values(89, ("4.4", "1", "4.4")); values(25, (None, "-3.1", None)); zoom(FULL); props("Bead", 3, 3)
ring(); mark("ring")

def cap():
    say("Under that goes a flat cap to shed the rain. That's a cube mashed down to a board, seven and a quarter inches square, and an inch and a half thick.")
    insert("cube"); pick(O[0] + 14, O[1] - 14, after=.2); zoom(BAR); values(89, ("7.25", "1.5", "7.25")); values(25, ("-19.685", "-24.935", "-19.685")); zoom(FULL); props("Cap", 3, 4)
cap(); mark("cap")

def post():
    say("Then the top of the old post, so I can see the knob sitting where it belongs. Another cube, five and a half square.")
    insert("cube"); pick(O[0] + 14, O[1] - 14, after=.2); values(89, ("5.5", "3.5", "5.5")); values(25, ("-19.685", "-27.435", "-19.685")); props("Post", 3, 2)
post(); mark("post")

def globe():
    say("Now the big ball can come in, and it doesn't cover up anything I still have to pick.")
    insert("ball"); pick(*O, after=.3); zoom(BAR)
    say("Five and a half across, six high, and five and a half through. There she is.")
    part(.02); scalebar(89); field(194, 99, "5.5"); field(278, 99, "6"); field(362, 99, "5.5"); accept(); zoom(FULL); props("Ball", 2, 0)
globe(); mark("globe")

def blocks():
    say("Here's the part I came for. I pick a piece, and down in the corner it tells me the size of the box it fits in.")
    part(.25); pick(O[0] - 25, O[1] + 10, after=.3); part(.6); zoom(STATUS); part(.65); move(100, 464, 1.0)
    say("Five and a half, six, and five and a half. That's six inches sawed off the end of a six-by-six post, with nothing to trim.")
    hush(.6); zoom(FULL)
    say("The cap is seven and a quarter square, by one and a half. That's a two-by-eight, right on the nose.")
    part(.02); pick(590, 368, after=.2); zoom(STATUS); part(.3); move(110, 464, .8); hush(.5); zoom(FULL)
    say("And the point is not quite two and a half across. That comes out of the end of a four-by-four.")
    part(.02); pick(O[0], 177, after=.2); zoom(STATUS); part(.3); move(100, 464, .8); hush(.5); zoom(FULL)
blocks(); mark("blocks")

def save_it():
    click(O[0], 177, after=.3)                      # a second click lets go of the point
    say("I'd better save it. Project, then Save As, and a name.")
    part(.4); click(27, 35); click(60, 106, after=.2); window("Save As"); look(); zoom((450, 260, 520)); typed("C:\\GATE\\Knob", .1); wait(.3)
    click(610, 334, after=.2); window("Save As", False); look(quiet=1.2, limit=20); zoom(FULL)
    say("Saving shuffles the colors around a bit, here on the screen. No harm in it. They come right again when I change the view.")
save_it(); mark("saved")

def iso(): click(197, 35, after=.4); click(212, 106, after=.3)
def front(): click(197, 35); click(207, 132, after=.3); click(338, 183, after=.3)
def turn():
    say("Now for a look at the corner of it. Isometric, off of the Viewing menu.")
    part(.45); iso(); log["spin"] = [round(stage.T - .05, 3), 0]; zoom((540, 305, 680), 1.6); move(760, 420, .9)
    say("Button, point, ball, bead, neck, and cap. That's a picture I can carry out to the shop, and I know what wood to pull off of the rack.")
    part(.3); hand(True)
    say("With the viewing hand I can tip it any way I like, and see it from all around.")
    drag(330, 330, 470, 330, 1, dur=2.4, steps=70); drag(470, 330, 250, 345, 1, dur=3.6, steps=100); drag(330, 300, 450, 260, 1, dur=2.6, steps=70)
    log["spin"][1] = round(stage.T, 3); mark("turn")
    zoom(FULL); say("That little button I'll whittle out of something hard. It's always the first thing to get broke.")
    part(.1); front(); iso(); zoom((540, 305, 680), 2.0); move(800, 440, 1.0)
turn(); finish(sys.argv[1] if len(sys.argv) > 1 else HOME + "/take.json")
