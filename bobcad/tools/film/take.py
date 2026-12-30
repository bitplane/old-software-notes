#!/usr/bin/env python3
"""one take: clean Windows disk, start BobCAD, record :374 while the fish is drawn and machined.
take.py NAME  ->  out/NAME.mkv, out/NAME.json (scene starts and cut intervals), shots/NAME_*.png"""
import os, sys, time, json, subprocess
T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T)
import drv
W = drv.W
dur = dict((a, float(b)) for a, b in (l.split() for l in open(W + '/voice/dur.txt')))
name = sys.argv[1]
subprocess.run(['bash', T + '/restart.sh'], check=True)
drv.home()
drv.step('m 400 300'); time.sleep(1)
rec = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'x11grab', '-draw_mouse', '0', '-framerate', '30',
    '-video_size', '800x600', '-i', ':374', '-c:v', 'libx264', '-qp', '0', '-preset', 'ultrafast', '-threads', '4',
    '-copyts', W + '/out/%s.mkv' % name], env=drv.env, stdin=subprocess.PIPE)
time.sleep(2)
marks = {'scenes': [], 'cuts': []}
cur = None; n = 0
def do(*steps, gap=.3):
    for s in steps:
        drv.step(s); time.sleep(gap)
def pic(tag):
    global n
    n += 1; drv.shot('%s_%02d_%s' % (name, n, tag))
def scene(i):
    global cur
    if cur:
        left = dur[cur[0]] + .5 - (time.time() - cur[1])
        if left > 0: time.sleep(left)
        pic(cur[0])
    cur = (i, time.time()) if i else None
    marks['scenes'].append((i, time.time()))
def cut(*steps):
    t = time.time(); do(*steps); marks['cuts'].append((t, time.time()))
def menu(x, y, ix, iy, wait=.9): do('c %d %d' % (x, y), 's .5', 'c %d %d' % (ix, iy), 's %s' % wait, gap=.2)
def fields(*v):
    for i, a in enumerate(v):
        if i: do('k Tab', gap=.15)
        do('t %s' % a, gap=.15)
ARC, LINE, POINT, EDIT, VIEWS, OTHER = (191, 27), (151, 27), (105, 27), (60, 27), (419, 27), (235, 27)
NCT, DRT = 'c 660 9', 'c 250 9'
def depth(down, step):
    do('c 597 70', 's 1.2', 'dc 678 134', 't %s' % down, 's .5', 'dc 678 238', 't %s' % step, 's 1')
    pic('depth'); do('c 542 440', 's .8')


def box_ok(x, y): do('c %d %d' % (x, y), 's .8')
def cust(ix, iy, sx, sy): do('c 570 46', 's .6', 'c %d %d' % (ix, iy), 's .7', 'c %d %d' % (sx, sy), 's 1')
def toolchange(y): do('c 715 27', 's .6', 'c 725 %d' % y, 's .7', 'c 622 %d' % y, 's 1')
def machine(iy, wait=1): do(NCT, 's .3', 'c 654 27', 's .5', 'c 648 %d' % iy, 's %s' % wait, gap=.2)

scene('L02'); do('s 1', 'm 390 10', 's 1.5', 'm 151 27', 's 1', 'm 235 27', 's 1', 'm 480 27', 's 1.5', 'm 320 320')
scene('L03'); menu(*ARC, 253, 64); fields(7.5, 0, 1.375, 0, 360); do('s .8'); pic('arc0'); box_ok(251, 245); do('c 223 51', 's 1')
scene('L04'); do('m 392 314', 's 2', 'm 598 314', 's 1.5', 'm 650 314', 's 2', 'm 392 314', 's 1', 'm 184 314', 's 1')
scene('L05'); menu(*OTHER, 270, 136); do('t .2', 's 1.8'); pic('cleanbox'); box_ok(225, 129); do('c 598 314', 's 2'); pic('spiral'); do('m 300 250', 's 1', 'm 392 314')
scene('L06'); do('c 480 27'); cut('s 2.5'); do(DRT, 's .4', 'c 222 71', 's 1.2', 'm 660 300', 's 1')
scene('L07'); do(NCT, 's .4'); cust(598, 65, 455, 65); pic('head'); do('m 640 160', 's .5'); cust(590, 83, 729, 299); pic('spindle')
scene('L08'); depth('-0.25', '0.125')
scene('L09'); machine(118, 2.5); pic('all'); do('m 250 300', 's 1', 'm 660 330', 's 1.5', 'm 660 480', 's 1')
scene('L10'); do('dc 546 9', 's 1.2'); do('c 245 51', 's 1.2', 'c 245 51', 's 1'); pic('zoomout')
scene('L11'); menu(*ARC, 253, 64); fields(6, -4.5, 7.5, 53.1301, 143.1301); do('s 1'); box_ok(251, 245); pic('arc')
scene('L12'); menu(*LINE, 190, 64); fields(10.5, 1.5, 14, 3.5); do('s .5', 'c 230 214', 's .8'); fields(14, 3.5, 13, 0); do('s .5'); box_ok(296, 214)
scene('L13'); do('c 223 51', 's 1'); pic('viewall')

import numpy as np
from PIL import Image
def screen():
    drv.shot('_now'); return np.asarray(Image.open(W + '/shots/_now.png').convert('RGB')).astype(int)
def dialog():
    """left and top of an open dialog's blue title bar, or None"""
    a = screen(); blue = (a[:, :, 2] > 120) & (a[:, :, 0] < 60) & (a[:, :, 1] < 60)
    for y in range(24, 560):
        run = 0
        for x in range(800):
            run = run + 1 if blue[y, x] else 0
            if run == 100: return (x - 99, y)
    return None
def dlg(dx, dy, how='c', wait=.6):
    d = dialog()
    if d is None: print('NO DIALOG', dx, dy, cur[0]); return
    do('%s %d %d' % (how, d[0] + dx, d[1] + dy), 's %s' % wait)
def ask():
    """'Place cursor at end of program?' -> Yes"""
    if dialog(): print('asked', cur[0]); dlg(89, 104)
def nose():
    a = screen()[70:560, 0:780]; c = (a[:, :, 0] < 90) & (a[:, :, 1] > 180) & (a[:, :, 2] > 180)
    ys, xs = np.nonzero(c); i = xs.argmin(); return int(xs[i]), int(ys[i]) + 70

scene('L14'); x0, y0 = nose(); print('nose', x0, y0)
menu(*EDIT, 101, 46, .4); do('c 258 82', 's .5', 'c 30 90', 's .3', 'c 770 %d' % (y0 + 4), 's .8'); pic('region')
menu(*EDIT, 80, 150); pic('mirrorbox'); dlg(11, 116); dlg(11, 196); pic('mirrorset'); dlg(151, 202, wait=1.5)
menu(*EDIT, 93, 64, .3); do('c 223 51', 's .8'); pic('whole'); print('nose', nose())
scene('L15'); menu(*ARC, 253, 64); fields(2.5, .75, .25, 0, 360); dlg(20, 206); fields(2, 0, 2.2, -50, 50); dlg(86, 206); pic('eyegill')
menu(*POINT, 141, 64); fields(2.5, .75); pic('pointbox'); dlg(106, 118, wait=1); do('m 182 290')
scene('L16'); do('m 66 314', 's 1', 'm 346 174', 's 1'); menu(*OTHER, 245, 64, .5); do('c 369 82', 's 1', 't .125', 's 2'); pic('offbox'); dlg(39, 89)
scene('L17'); do('s .5', 'c 346 174', 's 1.3', 'c 430 110', 's 1.3', 'k bracketright', 's 1.2'); pic('selok'); dlg(49, 89, wait=1.5); pic('offset'); dlg(148, 89)
scene('L18'); do('m 225 190', 's .5', 'm 560 250', 's .5', 'm 722 150', 's 1', 'm 718 478', 's 1', 'm 470 400')
scene('L19'); do('c 480 27'); cut('s 2.5'); do(DRT, 's .3', 'c 222 71', 's .8'); pic('ncview'); depth('-0.1', '0.1'); ask()
machine(100); ask(); do('c 158 282', 's .6', 'c 170 310', 's .6', 'k bracketright', 's 1'); ask(); pic('gill')
scene('L20'); do(NCT); toolchange(64); ask(); pic('tool2'); depth('-0.8', '0.25')
scene('L21'); machine(82); ask(); pic('drillbox'); dlg(87, 91); dlg(320, 76, 'dc'); do('t .1'); dlg(320, 110, 'dc'); do('t 6', 's .5'); pic('drillset'); dlg(140, 200)
do('c 121 300', 's 1', 'rc 121 300', 's 1'); pic('drilled')
scene('L22'); do(NCT, 's .5', 't G80', 'k Return', 's 1', 'm 620 500'); pic('g80')
scene('L23'); toolchange(46); ask(); machine(100); ask(); do('c 224 227', 's 1', 'c 262 228', 's 1', 'k bracketright', 's 1.5'); ask(); pic('outline')
scene('L24'); cust(595, 281, 727, 299); ask(); pic('end')
scene('L25'); do(NCT, 's .3', 'k ctrl+Home', 's 1'); pic('top'); do('m 600 189', 's 1.6', 'm 590 203', 's 1.6', 'm 590 217', 's 2', 'm 640 217', 's 2', 'm 610 231', 's 2', 'm 690 231', 's 1.5')
scene('L26'); menu(19, 27, 32, 100, 1); pic('refused'); do('s 3'); do('k Return', 's .5')
scene('L27'); do(NCT, 's .3', 'k Next', 's 1', 'm 620 300', 's 1', 'k Next', 's .8', 'm 640 420')
scene('L28'); do('dc 546 9', 's 1.2', 'c 223 51', 's 1', 'm 775 560'); pic('final'); do('s 6')
scene(None)
rec.stdin.write(b'q'); rec.stdin.flush(); rec.wait()
def save_marks():
    t0 = float(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=start_time', '-of', 'csv=p=0', W + '/out/%s.mkv' % name]))
    m = {'t0': t0, 'scenes': [(i, t - t0) for i, t in marks['scenes']], 'cuts': [(a - t0, b - t0) for a, b in marks['cuts']]}
    json.dump(m, open(W + '/out/%s.json' % name, 'w'))
save_marks(); print('done')
