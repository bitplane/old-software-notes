"""Drive GFA-DRAFT plus 3.13 in Hatari on hidden display :518 (inside tools/box)."""
import os, re, struct, subprocess, time, sys
from pathlib import Path
W = Path(os.environ['HOME'])/'tmp/oc-data-gfa-draft'
SHOP = os.environ.get('SHOP', '.')      # the workshop root
ENV = {**os.environ, 'DISPLAY': ':518'}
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
def sx(mx, my): return (int(round(72+2*mx)), int(round(397-2*my)))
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
    subprocess.run(['import','-display',':518','-window','root',str(p)], check=True); return p
MENU = dict(Desk=39, Preset=95, Lines=155, Window=215, Symbols=283, Options=355, Image=419, File=471)
def menu(m, y, w=1.0):
    "click the title (drops the menu), nudge, slide to the item (highlights), press"
    click(MENU[m],10,w=.8); move(MENU[m]+7,11,.4); move(MENU[m],y,.6); press(1,hold=.15,w=w)
def com(): click(50,313); move(300,200,.3)
def cmd(t, w=1.4):
    text(t[0], 1.0); text(t[1:]); key('Return', w=w)
def fname(n, w=4):
    "fill an open GEM file selector (pointer is moved first; the first Escape is often lost)"
    time.sleep(1.5); move(150,300,.2); key('Escape'); key('Escape'); text(n); key('Return', w=w)
def pause(): subprocess.run([SHOP+'/tools/pause','oc-data-gfa-draft'], capture_output=True)
def resume(): subprocess.run([SHOP+'/tools/pause','-r','oc-data-gfa-draft'], capture_output=True); time.sleep(.5)
def start(first="ZZ.000", w=14):
    "boot and answer the first file selector with the name"
    subprocess.run(['bash', str(W/'scripts/start.sh')], check=True)
    ctl_ready = W/'hatari.fifo'
    time.sleep(w); fname(first, 5)
def quit():
    resume() 
    try: ctl('hatari-shortcut quit')
    except Exception as e: print(e)
    time.sleep(3)

def boot(name='ZZ.000'):
    quit(); start(name)

ST = W/'st/T'
def crop(g):
    return subprocess.run(['import','-display',':518','-window','root','-crop',g,'rgb:-'],capture_output=True).stdout
def asking():
    "is the 'Save file' Yes/No box up?"
    p = W/'scripts/ask.rgb'
    c = crop('132x102+254+158')
    if not p.exists(): p.write_bytes(c); return True
    return c == p.read_bytes()
def stub(n):
    p = ST/(n+'.000')
    assert not p.exists(), n+' exists'
    p.write_bytes(bytes.fromhex('006000010001'))
def read(n, w=2.0):
    "File > Read image NAME.000, without saving what is on screen"
    menu('File',61,1.8)
    if asking(): click(351,231,w=1.2)
    else: print('no ask box before', n, flush=True); shot('noask_'+n)
    fname(n+'.000', w)
def save(): menu('File',29,2.5)
def park(): move(617,20,.3)
def preset(y, *clicks, ok=True):
    menu('Preset', y, 1.5)
    for c in clicks:
        if c[0]=='type': click(c[1],c[2],w=.3); key('Escape', w=.1); text(c[3])
        else: click(*c, w=.4)
    key('Return', w=1.0)
IMAGE, CURSOR, DIMS, HATCH, CIRC, LINES, CHARSET, LEVELS = 29, 45, 61, 77, 93, 109, 141, 205
ICON = dict(solid=(19,255), long=(19,285), short=(19,315), chain=(19,345), set1=(53,45), set2=(53,75), set3=(53,105), show=(53,195))
def icon(n): click(*ICON[n], w=.6)
def linecode(n): preset(LINES, (89+64*(n-1), 240))
def val(t): key('Escape', w=.2); text(t); key('Return', w=1.2)
def opt(y): menu('Options', y, 1.2)
def wmenu(y, w=1.5):
    "Window menu while a selection window is active: it drops on hover"
    move(MENU['Window'],10,.8); move(MENU['Window'],y,.8); press(1,hold=.15,w=w)
