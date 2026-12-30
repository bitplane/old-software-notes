#!/usr/bin/env python3
"""one take: boots from a clean Windows disk copy (put there before), records :362 while the drawing is made.
writes out/take.mkv and out/marks.json (scene starts and cut intervals, seconds into the recording)"""
import os, sys, time, json, subprocess
T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T)
import drv
W = drv.W
dur = dict((a, float(b)) for a, b in (l.split() for l in open(W + '/voice/dur.txt')))
subprocess.run(['bash', T + '/start.sh'], check=True)
drv.home()
def do(*steps, gap=.3):
    for s in steps:
        drv.step(s); time.sleep(gap)
do('c 786 12', 's 3')
drv.home(); do('m 600 250', 's 1')
name = sys.argv[1]
rec = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'x11grab', '-draw_mouse', '0', '-framerate', '30',
    '-video_size', '800x600', '-i', ':362', '-c:v', 'libx264', '-qp', '0', '-preset', 'ultrafast', '-threads', '4',
    '-copyts', W + '/out/%s.mkv' % name], env=drv.env, stdin=subprocess.PIPE)
time.sleep(2)
marks = {'scenes': [], 'cuts': []}
cur = None
def scene(i):
    global cur
    if cur:
        left = dur[cur[0]] + .5 - (time.time() - cur[1])
        if left > 0: time.sleep(left)
    cur = (i, time.time()) if i else None
    marks['scenes'].append((i, time.time()))
    if i: drv.shot(name + '_' + i)
def cut(*steps):
    """steps that are left out of the film (waits, the pointer going home)"""
    t = time.time(); do(*steps); marks['cuts'].append((t, time.time()))
def home(): cut('home')
BS = 'k BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace'
def row(n): return 486 - (n - 1) * 48
def shot_(n, az, sd, sl):
    do('c 130 %d' % row(n), 't %d' % az, 'k Tab', 't %d' % sd, 'k Tab', 't %d' % sl, 'k Tab', gap=.2)
def sides(l, r): do('t %d' % l, 'k Tab', 't %d' % r, 'k Tab', gap=.3)

scene('L02'); do('c 391 55', 's 7.5', 'c 394 482', gap=.4)
scene('L03'); do('s 1', 'm 95 31', 's 1', 'm 172 31', 's 1.5', 'c 23 55', 's 3.5', 'c 295 105', 's 2.5', 'c 632 77', 's 2')
scene('L04'); do('m 130 80', 's 1', 'm 250 80', 's 1', 'm 345 80', 's 1', 'm 560 80', 's 1', 'm 700 486')
scene('L05'); do('s .5', 'm 40 510', 's .5'); sides(10, -10)
scene('L06'); do('s .5'); shot_(1, 84, 50, -6)
scene('L07'); do('s .5'); sides(12, -12)
scene('L08')
for n, a in ((2, (88, 50, -10, 10, -14)), (3, (92, 40, -14, 8, -16)), (4, (95, 30, -8, 6, -8))):
    shot_(n, *a[:3]); sides(*a[3:])
scene('L09')
for n, a in ((5, (95, 30, 9, 12, -15)), (6, (92, 50, 12, 15, -18)), (7, (86, 50, 8, 14, -14)), (8, (82, 50, 4, 10, -10))):
    shot_(n, *a[:3]); sides(*a[3:])
scene('L10'); do('s 1.5', 'c 668 318', 's .8', 't 24', 'k Tab', 's 1.5', 'c 730 318', 's .5', 't Creek', 'k Return')
scene('L11'); do('c 28 31', 's .8', 'k a', 's 3', 't creek', 's 1.5', 'c 468 98', 's 2')
scene('L12'); do('c 282 31', 's .8', 'k q', 's 2', 'c 227 51', 's .7', 'c 227 51', 's .7', 'c 227 51', 's 1.5', 'm 420 180', 's .5', 'm 385 430', 's .5')
scene('L13'); do('k ctrl+s', 's 3', 't creek', 'k Return', 's 1.5', 'c 182 31', 's 1', 'k l'); cut('s 14')
do('c 782 35', 's 1.5', 'c 20 51', 's 2.5', 't creek', 's 1', 'k Return'); cut('s 28')
scene('L14'); do('c 784 90'); cut('s 3'); do('m 300 300', 's .5', 'k ctrl+z', 's .5', 'g 236 205 492 420'); cut('s 3')
scene('L15'); do('m 515 110', 's 1', 'c 515 156', 's 1.5', 'c 515 156', 's 2.5')
scene('L16'); do('c 269 206', 's 1.5', 'c 269 206', 's 2.5')
home()
scene('L17'); do('m 40 492', 's .5', 'm 180 492', 's .5', 'm 271 492', 's 2.5')
scene('L18'); do('c 244 31', 's .8', 'k 3', 's 1'); cut('s 3')
home()
scene('L19'); do('m 215 325', 's 1', 'm 130 328', 's 1', 'm 150 340', 's .5', 'c 60 31', 's .8', 'c 140 276', 's 1'); cut('s 3')
scene('L20'); do('m 540 267', 's .5', 'c 590 297', 's 1.2', 'c 535 334', 's 1')
scene('L21'); do('c 444 428', 's 2', 'c 368 340'); cut('s 6')
home()
scene('L22'); do('m 405 305', 's 1', 'c 60 31', 's .8', 'c 140 258'); cut('s 3'); do('c 108 248'); cut('s 3'); do('m 312 73', 's .5')
scene('L23'); do('c 318 73', 'k End', 'k BackSpace BackSpace BackSpace BackSpace', 't 8', 's .5', 'c 318 105', 'k End', 'k BackSpace BackSpace BackSpace BackSpace', 't 8', 's 2')
scene('L24'); do('c 152 74', 's 2', 'c 290 304', 's 2', 'c 368 340'); cut('s 7'); home(); do('m 330 250', 's .5', 'm 470 250', 's .5')
home()
scene('L25'); do('c 60 31', 's .8', 'c 140 294'); cut('s 4'); do('m 210 172', 's 1', 'm 440 195', 's 1')
scene('L26'); do('s .5', 'm 495 295', 's 3.5', 'm 586 295', 's 2')
scene('L27'); do('s 1', 'm 540 262', 's 2', 'm 540 310', 's 2', 'c 232 502', 's 1')
home()
scene('L28'); do('c 244 31', 's .8', 'k 1'); cut('s 4'); home(); do('c 60 31', 's .8', 'c 140 64', 's 1')
scene('L29'); do('c 269 206', 's 1', 'm 269 251', 's 1', 'c 269 251'); cut('s 4')
home()
scene('L30'); do('m 180 492', 's .8', 'm 271 492', 's 2', 'm 150 200', 's .8', 'm 400 200', 's .5')
scene('L31'); do('c 60 31', 's .8', 'c 140 308'); cut('s 4')
scene('L32'); do('m 495 295', 's 2.5', 'm 586 295', 's 3', 'm 540 318', 's 1')
scene('L33'); do('c 232 502', 's 1'); cut('s 3'); home(); do('c 244 31', 's .8', 'k 3'); cut('s 3'); do('k ctrl+w'); cut('s 3'); do('c 525 171', 'k End', BS, 't 100', 's .8', 'c 453 459'); cut('s 5')
home()
scene('L34'); do('s 1', 'm 195 380', 's 1', 'm 400 395', 's 1', 'm 655 411', 's 1', 'm 400 300', 's 1', 'm 760 470', 's 2')
scene('L35'); do('s 9')
scene(None)
time.sleep(1.5)
drv.shot(name + '_end')
rec.stdin.write(b'q'); rec.stdin.flush(); rec.wait()
t0 = float(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=start_time', '-of', 'csv=p=0', W + '/out/%s.mkv' % name]))
marks['t0'] = t0
marks['scenes'] = [(i, t - t0) for i, t in marks['scenes']]
marks['cuts'] = [(a - t0, b - t0) for a, b in marks['cuts']]
json.dump(marks, open(W + '/out/%s.json' % name, 'w'))
print('done', t0, marks['scenes'][-1])
