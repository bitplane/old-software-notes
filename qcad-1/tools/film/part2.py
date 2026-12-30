def shot(n):
    if REHEARSE: grab().save('%s/sh/%s.png' % (W, n))
def Z(x, y): return (round(567 + 105.2 * x), round(357 - 105.2 * y))
def zc(x, y, after=0.7): click(*Z(x, y), after=after, hold=False)
def b12():
    camera(*WORK); icon(306,83); click(*S(0, 0), after=0.8, hold=False); back(1)      # pan to the rivet
    for i in range(4): icon(240,83, after=0.6)
    camera(*WHOLE); wait(0.6)
say('b12', b12)
def b12b():
    camera(0, 72, 1024, 576); icon(49,240); icon(49,272, after=0.8); zc(-2.2, -0.93); icon(*INTER)
    zc(-0.871, 0); zc(0, 0.61, after=1.0); shot('r_cut1')
say('b12b', b12b)
def b12c():
    zc(2.2, 0.93); zc(0, -0.61); zc(0.871, 0, after=1.0); back(); shot('r_cut2')
say('b12c', b12c)
def b13():
    icon(49,144); icon(17,112); field(180,109,'0.375'); icon(*XY)
    field(180,132,'0'); field(180,150,'0'); click(567,357, after=1.0, hold=True); shot('r_rivet'); back()
say('b13', b13)
def b14():
    camera(*WHOLE); icon(218,83, after=1.0); click(1180,178, after=0.6, hold=False); wait(0.5)
    camera(*TOP); icon(49,112); icon(17,176); icon(*XY)
    camera(*WORK); pt(-7, -30); pt(7, -18, hold=True); back()
say('b14', b14)
def b15():
    camera(*WORK); icon(17,208); icon(49,240); click(*S(2, -30), after=0.8, hold=False); click(33,307, after=1.0, hold=False)
    camera(*DLG); shot('r_hdlg')
    click(575,412, after=0.5, hold=False); xdo('key','Home'); xdo('key','Down'); xdo('key','Down'); add(settle(0.2,0.3), 10); xdo('key','Return'); add(settle(0.3,0.4), 8)
    click(644,442, after=1.5, hold=False); camera(*WORK); back(); icon(17,240); icon(17,112); back(); wait(0.5)
say('b15', b15)
def b16():
    layer('sizes', 2, 0, 0); camera(*WORK); icon(49,176); icon(49,112); icon(*ENDS)
    click(*S(-5, -21.6), after=0.7, hold=False); click(*S(5, -21.6), after=0.7, hold=False)
    icon(*FREE); click(*S(0, -33), after=1.0, hold=True); shot('r_dim1')
    back(1)
say('b16', b16)
def b17():
    camera(*WORK); icon(49,112); icon(*CENTRE)
    click(*S(-8.5, 7.7), after=0.7, hold=False); click(*S(8.5, 7.7), after=0.7, hold=False)
    icon(*FREE); click(*S(0, 13.2), after=1.0, hold=True); back(1); shot('r_dim2')
say('b17', b17)
def b18():
    camera(*WORK); icon(49,176); click(754, 438, after=0.7, hold=False); icon(*FREE)
    click(*S(19, -12), after=1.0, hold=True); shot('r_dim3'); back()
say('b18', b18)
def note(text, height, x, y, look=True):
    camera(*WORK); icon(17,176, after=1.2)
    camera(0, 0, 768, 432); field(196, 94, height); click(390, 225, after=0.3, hold=False); xdo('key','ctrl+a'); xdo('key','Delete'); add(settle(0.2,0.3), 2)
    typ(text, per=2); click(388, 444, after=1.0, hold=False); camera(*WORK)
    click(*S(x, y), after=1.0, hold=True); back()
def b19():
    note('ICE TONGS', '2.4', -30, 9); shot('r_t1')
say('b19', b19)
def b19b():
    note('1 IN. SQUARE BAR', '1.3', 16, 2); note('3/4 IN. RIVET', '1.3', -27, -0.6); shot('r_t2')
say('b19b', b19b)
def b19c():
    icon(49,176); icon(17,208); icon(*FREE); click(*S(-14, 0), after=0.6, hold=False); click(*S(-0.45, 0), after=1.0, hold=True); back(); shot('r_arrow')
say('b19c', b19c)
def b20():
    camera(*WHOLE); icon(88,83, after=1.2); camera(*DLG)
    if REHEARSE: shot('r_save')
    typ('tongs.dxf'); xdo('key','Return'); add(settle(1.0,1.0), 15, hold=True); camera(*WHOLE); wait(0.5)
say('b20', b20)
exec(open(W + '/tools/part3.py').read())
