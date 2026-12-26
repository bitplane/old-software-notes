"""The dial is drawn in Visual CADD through its ordinary UI."""
from control import click, command, enter, field, key, move, pause, run, setting, write, x, zoom
from control import textline
from exchange import close_drawing, open_drawing

def idle():
    move(1050, 805)

def list_item(px, py, item_x, item_y, position='Home'):
    click(px, py)
    if position:
        key(position)
    click(item_x, item_y)

def step(shot, beat):
    action = ACTIONS.get((shot, beat))
    if action:
        action()

def intro():
    move(910, 790)
    pause(1)
    move(925, 290)

def editor():
    pause(4.0)
    move(197, 881)

def units():
    pause(.10)
    command('TBN')
    pause(.35)
    list_item(789, 543, 706, 640)
    pause(.45)
    list_item(599, 564, 520, 661)
    pause(2.15)
    list_item(600, 379, 541, 398)
    pause(2.12)
    click(792, 606)

def origin():
    pause(1.2)
    zoom('-85,-68', '100,68')
    setting('CP', 15)
    move(603, 469)
    pause(1.6)
    idle()

def circle_menu():
    click(96, 37)
    move(113, 107)
    pause(.55)
    move(232, 107)
    click(271, 107)
    move(603, 470)
    pause(.6)
    enter('0,0')

def rim():
    move(951, 470)
    pause(2.0)
    enter('60,0')
    key('Escape')
    idle()

def shaft():
    pause(.50)
    command('C2')
    move(603, 470)
    enter('0,0')
    move(673, 470)
    pause(1.55)
    enter('12,0')
    key('Escape')
    idle()

def left():
    pause(.35)
    command('C2')
    move(383, 470)
    pause(1.6)
    enter('-38,0')
    move(399, 470)
    pause(.7)
    enter('-35.5,0')
    key('Escape')
    idle()

def right():
    pause(2.9)
    command('C2')
    move(824, 470)
    enter('38,0')
    move(838, 470)
    pause(.6)
    enter('40.5,0')
    key('Escape')
    idle()

def symmetry():
    move(382, 491)
    pause(1.6)
    move(825, 491)
    pause(1.7)
    idle()

def yellow():
    pause(1)
    setting('CL', 1)
    setting('CP', 14)
    move(409, 61)
    pause(.55)
    idle()

def seed():
    click(96, 37)
    move(105, 56)
    pause(.5)
    move(225, 56)
    click(232, 56)
    move(870, 470)
    pause(.9)
    enter('46,0')
    move(916, 470)
    pause(1.1)
    enter('54,0')
    key('Escape')
    idle()

def pick():
    pause(.25)
    command('SB')
    click(891, 470)
    pause(2.45)
    click(184, 37)
    move(196, 82)
    pause(.5)
    move(339, 82)
    pause(.15)
    click(348, 100)

def fields():
    pause(1.8)
    field(176, 60, 8)
    pause(.8)
    field(323, 60, 180)
    pause(.40)
    key('Return')
    move(603, 470)

def copy():
    pause(1.27)
    enter('0,0')
    pause(.55)
    key('Escape')
    idle()

def spacing():
    pause(1.3)
    move(902, 480)
    pause(.80)
    move(826, 257)
    pause(.90)
    move(603, 163)
    pause(.90)
    move(378, 254)
    pause(.90)
    move(302, 484)

def dial_setting():
    pause(.55)
    move(375, 437)
    pause(1.5)
    idle()

def text_settings():
    command('TBT')
    pause(.4)
    field(492, 469, '5.5')
    list_item(625, 429, 605, 480, position=None)
    pause(1.1)
    click(528, 552)
    pause(1.2)
    click(795, 605)

def grind():
    command('TL')
    move(603, 300)
    pause(.9)
    enter('0,29')
    pause(1.0)
    write('GRIND')
    pause(1.5)
    key('Return')
    pause(.9)
    key('Return', 'Escape')
    idle()

def fine():
    move(407, 414)
    textline('-34,10', 'FINE')
    idle()

def coarse():
    move(789, 414)
    textline('32,10', 'COARSE')
    idle()

def dim_style():
    command('TBD')
    pause(.35)
    field(534, 508, '3')
    field(637, 376, '1')
    field(637, 396, '2')
    field(637, 419, '2')
    list_item(799, 377, 751, 473, position=None)
    list_item(799, 402, 756, 438, position=None)
    click(710, 329)
    field(491, 410, '4')
    click(478, 491)
    field(552, 556, '2')
    click(795, 606)

def dimlayer():
    setting('CL', 2)
    setting('CP', 11)
    command('TBD')
    pause(2.2)
    click(710, 329)
    pause(2.1)
    click(795, 606)
    idle()

def centers():
    command('DL')
    pause(.85)
    command('SN')
    click(383, 484)
    pause(1.55)
    command('SN')
    click(824, 484)

def gap():
    move(602, 673)
    pause(1.4)
    enter('0,-35')
    key('Escape')
    idle()

def bore():
    command('DD')
    click(603, 540)
    pause(1.2)
    click(520, 59)
    move(684, 568)
    pause(.6)
    enter('14,-17')
    key('Escape')
    idle()

def typical():
    zoom('-110,-82', '110,72')
    command('DD')
    click(445, 454)
    pause(1.35)
    click(201, 59)
    key('End')
    write(' TYP')
    click(435, 60)
    click(520, 59)
    move(369, 521)
    enter('-54,-15')
    key('Escape')
    idle()

def extents():
    command('DL')
    pause(.95)
    command('SQ')
    click(340, 445)
    pause(1.65)
    command('SQ')
    click(953, 445)

def width():
    move(647, 815)
    pause(.65)
    enter('0,-73')
    key('Escape')
    idle()

def manager():
    command('MGL')
    pause(.48)
    run('wmctrl', '-r', 'Layer Mgr', '-e', '0,44,113,-1,-1')
    pause(.37)

def layer_names():
    manager()
    for line_y, label in ((169, 'CUT'), (184, 'MARKS'), (198, 'DIMENSIONS')):
        click(80, line_y)
        key('Return')
        enter(label)
    move(77, 169)
    x('click', '--repeat', 2, '--delay', 100, 1)
    pause(.35)

def toggle_dimensions():
    click(90, 198)
    pause(.47)
    click(60, 126)
    pause(.65)

def hide_dimensions():
    toggle_dimensions()
    click(180, 102)
    zoom('-101,-72', '101,72')
    idle()

def restore_dimensions():
    manager()
    toggle_dimensions()
    click(180, 102)
    zoom('-123,-84', '83,72')
    idle()

def save_reopen():
    pause(.35)
    click(62, 59)
    pause(1.55)
    close_drawing()
    pause(1.35)
    open_drawing('VCD')
    idle()

ACTIONS = {
    ('01', 'wear'): intro, ('02', 'editor'): editor, ('02', 'units'): units,
    ('02', 'origin'): origin, ('03', 'circle'): circle_menu, ('03', 'rim'): rim,
    ('03', 'shaft'): shaft, ('04', 'left'): left, ('04', 'right'): right,
    ('04', 'symmetry'): symmetry, ('05', 'yellow'): yellow, ('05', 'seed'): seed,
    ('06', 'pick'): pick, ('06', 'fields'): fields, ('06', 'copy'): copy,
    ('07', 'spacing'): spacing, ('07', 'setting'): dial_setting,
    ('08', 'text'): text_settings, ('08', 'grind'): grind, ('08', 'fine'): fine,
    ('08', 'coarse'): coarse, ('09', 'dimlayer'): dimlayer, ('09', 'centers'): centers,
    ('09', 'gap'): gap, ('10', 'bore'): bore, ('10', 'typical'): typical,
    ('11', 'extents'): extents, ('11', 'width'): width,
    ('12', 'names'): layer_names, ('12', 'hide'): hide_dimensions,
    ('12', 'restore'): restore_dimensions, ('13', 'save'): save_reopen,
}
