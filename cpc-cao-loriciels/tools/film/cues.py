"""Narration and the keys to play on each beat of the film."""
from dataclasses import dataclass


@dataclass
class Cue:
    name: str
    words: str
    keys: list[str]
    framing: str = 'screen'
    rest: float = 0.75


def wait(seconds):
    return f'W {seconds}'


def key(symbol):
    return f'K {symbol}'


def enter(value, settle=0.27):
    return [f'T {value}', key('ret'), wait(settle)]


def commands(*values):
    return [action for value in values for action in enter(value)]


def node(x, y, z, between=0.35):
    return [key('N'), wait(0.48), *enter(x, between), *enter(y, between), *enter(z, 0.75)]


def button(symbol, after=0.45):
    return [key(symbol), wait(after)]


def point_of_view():
    return [*enter('POV', .75), *[action for value in (1050, 60, 69, 560) for action in enter(value, .55)]]


def file_name():
    return [*enter('SYS', .6), *button('ret'), *button('ret'), *button('ret'),
            *enter('B:WOODRACK', .65)]


BOOT = [wait(2), *enter('run"caocolor', 31)]

DRAW = [
    Cue('opening', 'This is C. A. O. by Loriciels, for the Amstrad C. P. C., from nineteen eighty-six. I need a roof over the firewood, and a deck that keeps the bottom row off the ground.', [], 'hero', rest=.6),
    Cue('help', 'At Commande, type H L P. Here is the command list. They are all three letters, and this program wants capitals.', [wait(1.9), *enter('HLP', 1.2)]),
    Cue('clear', 'There are five drawing cells. C C L selects one. E R A empties it. I clear all five before I start. Old links can turn up even when the node count says zero.',
        [wait(2), *commands('EFF', 'CCL1ERA', 'CCL2ERA', 'CCL3ERA', 'CCL4ERA', 'CCL0ERA')], 'prompt'),
    Cue('editor', 'E D T opens the editor. That count at the top is for cell zero. N asks for a new node. A node is just a point the timbers can run through.',
        [wait(.85), *enter('EDT', .95), key('N')], 'screen'),
    Cue('first_post', 'X runs along the rack, Y across it, and Z goes up. In centimetres, the first foot is minus one eighty, minus seventy, and zero.',
        [wait(3.4), *enter(-180, 1.0), *enter(-70, 1.0), *enter(0, .8)], 'coords'),
    Cue('floor_and_eave', 'Same X and Y for the next two. First thirty-five up where the deck meets the post. Then two hundred up to the eave.',
        [wait(1.3), *node(-180, -70, 35), *node(-180, -70, 200)], 'coords'),
    Cue('ridge', 'The ridge goes halfway across. Leave X at minus one eighty, put Y at zero, and raise Z to two hundred fifty-five.',
        [wait(1.0), *node(-180, 0, 255, .65)], 'coords'),
    Cue('other_post', 'Over we go to plus seventy on Y. X stays put. Two hundred at the far eave, thirty-five at the deck, and zero at the foot.',
        [wait(1.0), *node(-180, 70, 200), *node(-180, 70, 35), *node(-180, 70, 0)], 'coords'),
    Cue('end_view', 'Seven points, still crowded together. Escape gets me out of the editor. S H L shows the end, looking straight down the length of the rack.',
        [wait(2), *button('esc'), *enter('EFFSHL', 1.2), *enter('EDT', .8)]),
    Cue('first_link', 'Back in the editor, Delete redraws and resets the point pair. Space steps to node two. V joins the previous node to this one, then steps ahead for you.',
        [wait(1.2), *button('del', 1.5), *button('space', 2.8), *button('V', .8)]),
    Cue('frame', 'Keep pressing V. Up to the eave, over the ridge, and down the far leg. I stop at the seventh point. This end has six links.',
        [wait(1.0), *button('V', .8), *button('V', .8), *button('V', .8), *button('V', .8), *button('V', .8), *button('esc'), *enter('EFFSHL', .85), 'S end-frame']),
    Cue('copy_cells', 'I only have to lay that end out once. C O P takes the source cell first. That is zero. Send the copy to cell one.',
        [wait(.95), *enter('COP', 1.1), *button('0', 2.2), *button('1', .8), *button('O', .85)], 'prompt'),
    Cue('copy_offset', 'The X move is three hundred sixty. Put zero for Y and zero for Z. At Confirmer, press the letter O for oui, for yes.',
        [wait(.6), *enter(360, 1.05), *enter(0, 1.15), *enter(0, 1.8), *button('O', .8)], 'prompt'),
    Cue('eye', 'P O V sets where the eye is. Set the distance to one thousand fifty, then the two angles to sixty and sixty-nine. Five hundred sixty is the eye-to-screen distance.',
        [wait(1.1), *point_of_view()], 'prompt'),
    Cue('two_ends', 'Clear with E F F, then S P O draws all the cells in perspective. There are the two ends. The space between them is the length of the stack.',
        [wait(1.8), *enter('EFFSPO', 3.3), 'S ends']),
    Cue('roof', 'Now cell two for the three long roof timbers. Redraws would all look alike if I left them green, so I use I N K three for yellow.',
        [wait(.7), *commands('CCL2', 'INK3', 'EDT')]),
    Cue('eave_rail', 'The first rail goes eave to eave. Minus one eighty at this end, plus one eighty at the other. Both are seventy forward and two hundred up.',
        [wait(.55), *node(-180, -70, 200), *node(180, -70, 200)], 'coords'),
    Cue('ridge_rail', 'The ridge is at the same ends, but on the middle line and two hundred fifty-five up. I put in the right end first this time.',
        [wait(.6), *node(180, 0, 255), *node(-180, 0, 255)], 'coords'),
    Cue('back_rail', 'Last is the back eave. Y is plus seventy on both points. Z is back to two hundred.',
        [wait(.5), *node(-180, 70, 200), *node(180, 70, 200)], 'coords'),
    Cue('roof_links', 'Draw this cell in perspective, then come back to link it. Delete, Space, V. That is the first rail. An extra Space skips the join to the ridge.',
        [wait(.7), *button('esc'), *commands('EFFSHP', 'EDT'), *button('del', .7), *button('space', .8), *button('V', .85), *button('space', 1.0)]),
    Cue('roof_done', 'V again for the ridge. Space to skip the next join, then V for the far eave. Now the two end frames carry three straight rails.',
        [wait(.55), *button('V', 1.1), *button('space', 1.1), *button('V', .9), *button('esc'), *enter('EFFSPO', 3.3), 'S roof']),
    Cue('deck', 'The firewood wants air underneath too. Cell three gets the deck. I use I N K one for red. All four corners sit thirty-five centimetres up.',
        [wait(1.2), *commands('CCL3', 'INK1', 'EDT')]),
    Cue('deck_points', 'Go right around the corners. From the left front, cross to the right, go back to the far post, then come left along the back. The long sides share the posts. All four corners get thirty-five for Z.',
        [wait(.6), *node(-180, -70, 35), *node(180, -70, 35), *node(180, 70, 35), *node(-180, 70, 35)], 'coords'),
    Cue('deck_links', 'Clear and look down on it with S H T. In the editor I can now step right around the rectangle with V. The fourth link closes it.',
        [wait(1.0), *button('esc'), *commands('EFFSHT', 'EDT'), *button('del', .65), *button('space', .65),
         *button('V', .54), *button('V', .54), *button('V', .54), *button('V', .75), *button('esc')]),
    Cue('three_views', 'S H three shows front, end, and top for the cell I am in. The deck is a line in both upright views. From above you can see the full rectangle.',
        [wait(1.0), *enter('EFFSH3', 1.1), 'S deck-views']),
    Cue('all', 'Back to S P O for the whole rack. The yellow ridge is over the middle. Those red rails are far enough up to get a broom under the wood.',
        [wait(.8), *enter('EFFSPO', 4.2), 'S assembled', 'M assembled-detail']),
    Cue('save_name', 'To keep it, open S Y S. Return three times gets to Dessin, the drawing name. B colon puts the file on the data disk. I call it Woodrack.',
        [wait(.7), *file_name()], 'settings'),
    Cue('save', 'S A V writes all the cells to that one file. Give the disk a moment to finish.',
        [wait(.6), *enter('SAV', .6)], 'prompt'),
]

REOPEN = [
    Cue('reopen', 'I started the computer again. Set the same disk name in S Y S. Three Returns to Dessin, then B colon Woodrack.',
        [wait(1.1), *file_name()], 'settings'),
    Cue('load', 'L O D reads it back. Once the prompt returns, select cell zero so the program takes up the loaded cell count.',
        [wait(.85), *enter('LOD', 1.2), 'M load-cut-in', wait(17), 'M load-cut-out',
         wait(2.2), *enter('CCL0', 2.2)], 'screen'),
    Cue('recover', 'Use the same eye position again. One thousand fifty for distance, sixty and sixty-nine for the angles, then five hundred sixty. S P O draws the whole rack. The colors came back with it.',
        [wait(.4), *point_of_view(), *enter('EFFSPO', 4.4), 'S reopened']),
    Cue('closing', 'Two matching ends, a roof that sheds rain, and enough room for the bottom row to dry. That will do for the cuts.', [], 'hero', rest=2.1),
]
