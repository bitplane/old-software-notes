# reopen.py NAME... : restart, then load each file, print its data, take a picture and a COPY of its drawing
import sys, os, time, subprocess, hashlib
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, W+'/scr')
import d
from specs import *
from PIL import Image
def boot():
    subprocess.run(['bash', W+'/scr/boot.sh'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); d.warped = False; d.focus(); state['set'] = False
state = {'set': False, 'hid': 1}
def settled(f='printer.dat'):
    n = -1
    while os.path.getsize(f) != n: n = os.path.getsize(f); time.sleep(1.5)
def load_obj(n):
    y0 = hl()[0]; sel(y0+32); ent(1); load(); shot('loadbox'); ent(.8); line(n, 1); shot('loadname'); ent(1); load(); until(is_obj, 'object menu after load')
def view(n):
    s = S[n]
    pdata(n+'.re')
    if not s['E'] and not s['F']:
        sel(153); ent(1); load(); until(is_bar, 'bar'); sub(2, 184); stable(2); shot('pic-'+n); esc(2); toobj(); return 'list'
    sel(217); ent(1); load()
    if not state['set']:
        k('Up'); k('Up'); k('Up'); k('Right'); k('Down'); k('Down'); k('Down'); state['set'] = True; state['hid'] = 1
    want = 2 if s['F'] else 0        # hidden edges: dotted if there are faces, else visible
    k('Up')
    while state['hid'] != want:
        k('Right' if want > state['hid'] else 'Left'); state['hid'] += 1 if want > state['hid'] else -1
    k('Down'); shot('box-'+n)
    ent(1); ref = Image.open(W+'/scr/done.png').tobytes()
    until(lambda: grab().crop((60,430,150,485)).tobytes() == ref, 'end of drawing', 600); time.sleep(1); shot('pic-'+n)
    m = os.path.getsize('printer.dat'); tap('Alt_L', .2); time.sleep(1.5); settled()
    open('out/%s.prn' % n, 'wb').write(open('printer.dat','rb').read()[m:])
    ent(1); load(); until(is_obj, 'menu after drawing'); return 'drawing'
open(W+'/out/reopen.pid','w').write(str(os.getpid()))
boot()
for n in sys.argv[1:]:
    for go in (1, 2):
        t = time.time()
        try:
            load_obj(n); v = view(n); other()
            same = open('out/%s.re.txt' % n,'rb').read(); open('out/reopen.pid','w').write(str(os.getpid()))
            print('opened', n, v, int(time.time()-t), 'title-ok' if (b'(%s\r' % n.encode()) in same else 'TITLE?', flush=True); break
        except (SystemExit, Exception) as e:
            print('FAIL', n, repr(e), flush=True); boot()
print('end', flush=True)
