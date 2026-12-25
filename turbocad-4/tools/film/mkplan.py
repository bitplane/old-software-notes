#!/usr/bin/python3 -I
"""mkplan.py - writes plan.txt, every step of the drawing, from the numbers in geo.py. Positions are inches on the sheet; the tree stands at 45,60."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo import T
X, Y = 45, 60; o = []
def step(n, *l): o.append('// ' + n); [o.extend(s.strip('\n').split('\n')) for s in l]
COL = dict(stone='k Home\nw .2\ni Properties|225,130', tan='k Home\nw .2\ni Properties|225,162', sienna='k Home\nw .2\ni Properties|225,210', wheat='k Home\nw .2\ni Properties|225,258', gold='k Home\nw .2\ni Properties|225,194',
  grass='k Home\nk Next\nk Next\nw .2\ni Properties|225,162', bark='k End\nw .2\ni Properties|225,210')
def brush(x, color, pen=''):  # right-click a tool button: solid fill, its color
    return f'r {x},33\nw .5\n{pen}i Properties|125,18\ni Properties|75,148\nw .2\ni Properties|291,61\nw .4\n{COL[color]}\nw .3\nshot br-{color}\ni Properties|374,61\nw .3'
WIDE = 'i Properties|80,18\nset Properties|232,253|.03\nk Tab\nw .2\n'
THIN = WIDE.replace('.03', '0')
def ins(a, b): return f'menu 136 {a} {b}'
def snap(key, *ps): return '\n'.join(f'L {a:.2f},{b:.2f}\nk {key}' for a, b in ps)
def g(v): return f'{v:g}'
def pt(a, b): return f'P {a:g},{b:g}'
def circle(around): return f'c 187,899\nf {around}\nk Return\nw .4\nk Escape'
def board(a): b = a+5.5; e = .4; return snap('i', (X-b*T+e, Y-b+e), (X+b*T-e, Y-b+e), (X+a*T-e, Y-a-e), (X-a*T+e, Y-a-e))
step('new', 'k Escape\nk Escape\nk shift+a\nk Escape\nk ctrl+n\ni New TurboCAD Drawing|27,174\nw .8')
step('units', 'menu 362 227\nw .5\ni Drawing Setup|225,176\nf 1" = 1\'-0"\nk Tab\ni Drawing Setup|157,298\nk End\nk Return\ni Drawing Setup|199,294\ni Drawing Setup|199,294\nw .3\nshot units\ni Drawing Setup|53,394\nw .6')
step('dimset', 'r 592,33\nw .5\ni Properties|158,18\nset Properties|208,268|12\nshot dimset\ni Properties|374,61\nw .3')
step('barkset', brush(503, 'bark'))
step('trunk', ins(99, 99), pt(X, Y), circle(60), 'shot trunk')
step('slants', ins(31, 31), pt(X, Y), 'e 70|60\nk Return', pt(X, Y), 'e 70|120\nk Return\nk Escape')
F = 15.5
step('levels', ins(31, 48), '\n'.join(pt(X, Y-F-d) for d in (0, 5.5, 6, 11.5, 12, 17.5)), 'k Escape\nshot levels')
step('woodset', brush(460, 'tan', WIDE))
FIN = 'r 760,300\nc 820,389\nw .4\nk Escape'
for i in range(3): step(f'board{i+1}', ins(65, 116), board(F+6*i), FIN, f'shot board{i+1}')
def dim(a, y, i): b = a+5.5; e = .3; return ins(167, 167) + '\n' + snap('v', (X-b*T+e, Y-b+e), (X+b*T-e, Y-b+e)) + f'\nM {X},{y}\nw .4\nk Escape'
step('sizes', dim(F+12, 15.4, 0), dim(F+6, 11.8, 1), dim(F, 8.2, 2), 'shot sizes')
step('thicker', f'c 338,33\nM {X},{Y-3}\nw .4\ne 78|1.2\ne 162|1.2\nk Return\nw .5\nshot thicker\nk Escape')
R = 17.5; b0 = F+17.5; b1 = R+17.5
step('newlevel', ins(31, 48), pt(X, Y-b1), 'k Escape')
step('stretch1', f'menu 268 48\nw .3\nD {X-24},{Y-13} {X+24},{Y-b0-1}\nw .4', snap('v', (X-b0*T+.4, Y-b0+.3)), 'w .3', f'L {X-b1*T+.4:.2f},{Y-b1+.3}\nk i\nw .6\nshot stretch1')
d = 2*T; w0 = (F*T)
step('stretch2', f'D {X+w0-d-2:.2f},{Y-15} {X+24},{Y-b1-1}\nw .4', snap('v', (X+b0*T-d-.4, Y-b1+.3)), 'w .3', f'L {X+b1*T-.4:.2f},{Y-b1+.3}\nk i\nw .6\nk Escape\nshot stretch2')
step('unguide', 'k Escape\nmenu 62 142 193 250\nw .4\nshot unguide')

def radial(n, x=270): return f'c 62,11\nc 62,245\nw .2\nm {x-6},245\nc {x},262\nw .5\ne 365|6\nw .3\n' + pt(X, Y) + f'\nw .4\nc 450,899\nf 60\nk Return\nw .8\nshot {n}\nk Escape'
def boxes(*q): return ins(65, 133) + '\n' + '\n'.join(pt(a, b) + '\n' + pt(c, d) + '\nw .2' for a, b, c, d in q) + '\nk Escape'
def lines(*q): return ins(65, 65) + '\n' + '\n'.join(pt(a, b) + '\n' + pt(c, d) + '\nw .2' for a, b, c, d in q) + '\nk Escape'
def none(x): return f'r {x},33\nw .5\ni Properties|125,18\ni Properties|75,115\nw .2\ni Properties|374,61\nw .3'
def text(h, *l): return f'menu 136 150\ne 78|{h}\nM {l[0][0]},{l[0][1]}\nw .2\n' + '\n'.join(f'M {a},{b}\nw .2\nt {t}\nk Return\nw .2\nk Escape\nmenu 136 150' for a, b, t in l) + '\nk Escape'
def cr(r): return pt(X, Y) + f'\nc 76,899\nf {r}\nk Return\nw .2'
step('pickseat', 'k Escape\nc 338,33', f'M {X-8},{Y-20}\nshot pick1', *[f'S {a:.2f},{b:.2f}' for a, b in ((X-8, Y-26), (X-8, Y-32))], 'w .4\nshot pickseat')
step('seats', radial('seats', 310))
step('dashset', 'r 460,33\nw .5\ni Properties|125,18\ni Properties|75,115\nw .2\ni Properties|80,18\ni Properties|75,200\nset Properties|228,149|.4\nset Properties|232,253|0\nk Tab\nw .3\nshot dashset\ni Properties|374,61\nw .3')
step('leg', boxes((X+20.25, Y-1.75, X+39.25, Y+1.75), (X+20.25, Y-1.75, X+23.75, Y+1.75), (X+35.75, Y-1.75, X+39.25, Y+1.75)))
step('cleat', boxes((X-1.75, Y-34, X+1.75, Y-18.5)), 'shot leg')
step('pickleg', 'c 338,33', f'M {X+28},{Y+1.75}', *[f'S {a:.2f},{b:.2f}' for a, b in ((X+23.75, Y+.7), (X+35.75, Y+.7), (X-1.75, Y-30))], 'w .4\nshot pickleg')
step('legs', radial('legs'))
step('heartset', brush(503, 'gold'))
step('heart', ins(99, 99), cr(10), 'k Escape')
step('ringset', none(503))
step('rings', ins(99, 99), cr(7), cr(4), cr(1.5), cr(16.6), 'k Escape\nshot rings')
step('earthset', brush(614, 'sienna'))
step('earth', f'c 338,33\nM {X-16.6:.2f},{Y}\nS {X-11.5},{Y}\nw .5\nshot earth0\nmenu 182 57\nw .8\nc 338,33\nk Escape\nw .3\nshot earth')
step('grassset', brush(503, 'grass'))
step('grass', ins(99, 99), cr(41), 'k Escape\nshot grass0')
step('back', f'c 338,33\nM {X},{Y+41}\nw .5\nmenu 182 160\nw .6\nc 338,33\nk Escape\nmenu 97 31\nw .6\nshot back')
ox, oy = X+35*T, Y+35
step('angle', ins(167, 304), f'M {X-12},{oy}\nM {ox-3*T:.2f},{oy-3}\nM {ox-13:.2f},{oy-7.5}\nw .5\nk Escape\nshot angle')
step('view', 'menu 97 142', 'w .4', 'M 48.2,80.4\nM 68.2,99.4\nw .3\ni Create Named View|110,44\nt CORNER\ni Create Named View|263,21\nw .6')
step('frame', 'menu 136 184', pt(90, 57), pt(130, 95), 'i Named View|100,37\nt CORNER\nw .2\ni Named View|262,26\nw .8\nk Escape\nshot frame')
step('caption', text(2.5, (90, 54.5, 'One corner, twice as large. Set the saw to 30.')))
step('stripset', brush(460, 'tan', 'i Properties|80,18\ni Properties|75,113\nw .2\nset Properties|232,253|.03\nk Tab\nw .2\n'))
x0, yb, yt = 3, 1, 6.5; K = .125/(3**.5/2); L = [2*T*(a+5.5) for a in (29.5, 23.5, 17.5)]; e = 5.5*T
c = x0+K; cut = [(c, yb, c+e, yt)]; c += L[0]; cut.append((c, yb, c-e, yt)); u = c-e+K+L[1]; cut.append((u-e, yb, u, yt)); c = u-e+K+L[2]; cut.append((c, yb, c-e, yt)); END = c+K-x0
step('strip', boxes((x0, yb, x0+96, yt)), lines(*[[round(v, 2) for v in q] for q in cut]), 'shot strip')
step('names', text(2.5, (19, 5, '40 7/16'), (54, 5, '33 1/2'), (80, 5, '26 9/16'), (72, 11.5, 'Cut 6 boards like this')), 'shot names')
step('side', boxes((101.3, 12, 104.8, 25), (116.8, 12, 120.3, 25), (101.3, 25, 120.3, 28.5), (101.25, 28.5, 107.5, 30), (108.25, 28.5, 114.5, 30), (115.25, 28.5, 121.5, 30)))
step('stoneset', brush(460, 'stone'))
step('stones', boxes((99.8, 10.5, 106.3, 12), (115.3, 10.5, 121.8, 12)))
step('height', ins(167, 184), snap('v', (120.1, 12.3), (121.3, 29.8)), 'M 126,21\nw .4\nk Escape\nshot height')
step('sets', text(2.5, (97, 34.5, '6 sets of legs like this')))
step('words', text(2.5, (90, 47, '6 of 2 x 6 x 8 ft, seat'), (90, 43, '3 of 4 x 4 x 8 ft, legs'), (90, 39, '1 of 2 x 4 x 8 ft, under the seat')), 'shot words')
step('title', text(3.5, (90, 101, 'Bench around an old tree')))
step('look', 'k Escape\nm 1240,560\nw 1\nshot all')
if __name__ == '__main__': print('strip ends', round(END, 2)); assert END < 96
open('plan.txt', 'w').write('\n'.join(o) + '\n')
