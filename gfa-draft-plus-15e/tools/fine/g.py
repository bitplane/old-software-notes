"""Drive GFA-DRAFT plus 1.5E in Hatari on hidden display :468 (inside tools/box)."""
import os, re, struct, subprocess, time, sys
from pathlib import Path
W = Path(os.environ['HOME'])/'tmp/oc-data-gfa-draft-plus-15e'
SHOP = os.getcwd()                    # run from the workshop root
ENV = {**os.environ, 'DISPLAY': ':468'}
def ctl(c):
    fd = os.open(W/'hatari.fifo', os.O_WRONLY | os.O_NONBLOCK)
    with os.fdopen(fd, 'w') as f: f.write(c+'\n')
def x(*a): subprocess.run(['xdotool', *map(str, a)], check=True, env=ENV)
def pos():
    with open(W/'hatari.log','rb') as log:
        log.seek(0,2); ctl('hatari-debug m b $21EC-$21F0'); buf=b''
        for _ in range(600):
            time.sleep(.02); buf += log.read()
            m = re.search(rb'000021EC: ((?:[0-9A-Fa-f]{2} ){4})', buf)
            if m: return struct.unpack('>HH', bytes.fromhex(m[1].decode()))
    raise RuntimeError('no pointer position')
def move(px, py, w=.15):
    for _ in range(25):
        a,b = pos(); dx,dy = px-a, py-b
        if not dx and not dy: time.sleep(w); return
        x('mousemove',320,200,'mousemove_relative','--', max(-112,min(112,dx)), max(-112,min(112,dy)))
        time.sleep(.08)
    raise RuntimeError(f'pointer could not reach {px},{py}: {pos()}')
def down(b=1): x('mousedown', b)
def up(b=1): x('mouseup', b)
def press(b=1, hold=.1, w=.7): down(b); time.sleep(hold); up(b); time.sleep(w)
def click(px, py, b=1, w=.8): move(px,py); press(b, w=w)
def leave(px=300, py=200): move(px,py); press(3, hold=1.2, w=.8)
def sx(mx, my): return (int(round(5+4*mx)), int(round(380-4*my)))
def clickmm(mx,my,b=1,w=.8): click(*sx(mx,my), b, w)
def drag(a, b, w=.8):
    move(*a); down(); time.sleep(.5); move(*b, .5); up(); time.sleep(w)
def key(*k, w=.3):
    for i in k: x('key','--delay',60,i); time.sleep(.1)
    time.sleep(w)
def text(t, w=.4):
    for i,p in enumerate(t.split('-')):     # "-" by name arrives as "/": use the keypad key
        if i: x('key','KP_Subtract'); time.sleep(.15)
        if p: x('type','--delay',70,'--',p)
    time.sleep(w)
def shot(name='s', w=.3):
    time.sleep(w); p = W/'shots'/(name+'.png')
    subprocess.run(['import','-display',':468','-window','root',str(p)], check=True); return p
MENU = dict(Desk=40, Preset=96, Lines=155, Window=215, Symbols=283, Options=355, Image=427, File=487)
def menu(m, y, w=1.0):
    "y = pixel row of the item"
    move(300,200,.2); move(MENU[m],10,.5); click(MENU[m], y, w=w)
def com(): menu('Options', 252); click(300,200)
def cmd(t, w=1.4):
    text(t[0], 1.0); text(t[1:]); key('Return', w=w)
def fname(n, w=4):
    "fill an open GEM file selector (pointer is moved first; the first Escape is often lost)"
    time.sleep(1.5); move(150,300,.2); key('Escape'); key('Escape'); text(n); key('Return', w=w)
def pause(): subprocess.run([SHOP+'/tools/pause','oc-data-gfa-draft-plus-15e'], capture_output=True)
def resume(): subprocess.run([SHOP+'/tools/pause','-r','oc-data-gfa-draft-plus-15e'], capture_output=True); time.sleep(.5)
def start(first, w=28):
    "boot and answer the first file selector with the name"
    subprocess.run(['bash', str(W/'scripts/start.sh')], check=True)
    ctl_ready = W/'hatari.fifo'
    time.sleep(w); fname(first, 5)
def quit():
    resume() 
    try: ctl('hatari-shortcut quit')
    except Exception as e: print(e)
    time.sleep(3)

def newimg(): menu('Image',108); click(267,232,w=1.5)
def saveas(n): menu('File',44); fname(n)
def save(): menu('File',28,4)
def read(n):  # blank drawing if n is new
    menu('File',60); time.sleep(1.5); click(*CANCEL_SAVE, w=.5); fname(n)
CANCEL_SAVE=(366,232)
def park(): move(617,20,.3)
def preset(y, *clicks, ok=True):
    menu('Preset', y, 1.5)
    for c in clicks:
        if c[0]=='type': click(c[1],c[2],w=.3); key('Escape', w=.1); text(c[3])
        else: click(*c, w=.4)
    key('Return', w=1.0)
LINES, CHARSET, PLOT, IMAGE, DIMS, HATCH, CIRC = 124, 172, 204, 28, 60, 76, 92
STYLE = {1:(127,129),2:(247,129),3:(367,129),4:(487,129)}
def style(n): preset(LINES, STYLE[n])
def linecode(n): preset(LINES, (87+64*(n-1), 290))
