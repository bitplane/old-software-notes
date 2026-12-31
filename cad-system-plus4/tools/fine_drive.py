# runs inside the sandbox beside xplus4:  drive.py W make|open NAME...
import os, re, socket, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fine_bodies import B
W, mode, names = sys.argv[1], sys.argv[2], sys.argv[3:]
for _ in range(60):
    try: s = socket.create_connection(('127.0.0.1', 6510), timeout=5); break
    except OSError: time.sleep(.5)
s.settimeout(.05)
def mon(c, go=True):
    s.sendall((c+'\n').encode()); out=''; end=time.time()+6; last=None
    while time.time()<end:
        try:
            d=s.recv(65536)
            if not d: raise SystemExit('monitor closed')
            out+=d.decode('latin1'); last=time.time()
        except socket.timeout:
            if re.search(r'\(C:\$[0-9a-f]{4}\) $', out) and time.time()-last>.08: break
    if go: s.sendall(b'x\n')
    return out
def screen():
    mon('bank ram', False); out = mon('m 0c00 0fe7', False); mon('bank default')
    codes=[]
    for l in out.split('\n'):
        m=re.search(r'>C:[0-9a-f]{4}(.*)', l)
        if m: codes += [int(t,16) for t in re.findall(r'\b[0-9a-f]{2}\b', m.group(1))[:16]]
    t=''.join(chr(c+96) if 1<=(c&127)<=26 and False else (chr((c&127)+96) if 1<=(c&127)<=26 else (chr(c&127) if 32<=(c&127)<64 else ' ')) for c in codes[:1000])
    return '\n'.join(t[i:i+40] for i in range(0,len(t),40))
def keys(t, w=.3): mon('keybuf '+t); time.sleep(w)
def wait(word, t=40):
    end=time.time()+t
    while time.time()<end:
        sc=screen()
        if word in sc: return sc
        time.sleep(.3)
    mon(f'screenshot "{W}/shots/stuck.png" 2')
    raise SystemExit(f'no "{word}" on screen:\n'+re.sub(r'\n\s*\n','\n',screen()))
def item(k, w=.3): keys('\\x11'*k+'\\x0d', w)
def num(v):
    if float(v).is_integer() and abs(v)<1e15: return str(int(v))
    t=repr(float(v))
    return re.sub(r'^(-?)0\.', r'\1.', t)
def datalines(n, items):
    cur=[]
    for it in items:
        if cur and len(','.join(cur+[it]))>60: yield f'{n} data {",".join(cur)}'; n+=1; cur=[]
        cur.append(it)
    yield f'{n} data {",".join(cur)}'
def leave():
    item(6); wait('vege'); wait('ready.')
def run():
    keys('run\\x0d'); wait('rajzolas')
def storage(key, name, t):
    item(5); wait('targy mentes'); keys(key); wait('nev'); keys(name+'\\x0d', t); keys('\\x20'); wait('rajzolas')
def make(name):
    if name=='flag-resaved':
        run(); storage('1','flag',4); storage('2',name,4); leave(); print('saved',name,flush=True); return
    pts, edges, view, rp, rE = B[name]
    lines = list(datalines(8020, [num(v) for p in pts for v in p]+['999'])) + list(datalines(9020, [num(v) for v in edges]+['999']))
    for l in lines: keys(l+'\\x0d', .25)
    time.sleep(.5); run()
    if rp: item(2,1); wait('rajzolas')
    if rE: item(3,1); wait('rajzolas')
    storage('2', name, 4)
    leave()
    print('saved', name, flush=True)
def expected(name):
    sys.path.insert(0,W+'/scripts')
    from read_cadc4 import parse
    return parse(open(f'{W}/out/{name}.seq','rb').read())
def checksum():
    keys('s=0:fori=1toim:s=s+i*(x(i)+3*y(i)+7*z(i)):next\\x0d', .5)
    keys('fori=1tojm:s=s+i*e(i):next:?"chk";im;jm;s;"end"\\x0d', .5)
    sc=wait('end', 20)
    for _ in range(20):
        m=re.search(r'chk(?!")\s*(.*?)\s*end', screen().replace('\n',''))
        if m: return m.group(1)
        time.sleep(.5)
    return '?'
def openit(name):
    pts, edges, view, rp, rE = B[name]
    run()
    storage('1', name, 4)
    item(1); wait('fopont'); 
    keys(''.join(num(v)+'\\x0d' for v in view), 2.0); keys('\\x20'); wait('rajzolas')
    item(4, 6 if len(pts)>100 else 3.5)
    mon('warp off'); time.sleep(.6)
    mon(f'screenshot "{W}/shots/{name}.png" 2'); time.sleep(.4)
    sc = screen()
    note = 'HIBAS' if 'hibas' in sc else ('ERROR '+' '.join(l.strip() for l in sc.split('\n') if 'error' in l) if 'error' in sc else 'drawn')
    mon('warp on')
    if note.startswith('ERROR'):
        keys('goto1010\\x0d'); wait('rajzolas')
    else:
        keys('\\x0d', .8); wait('rajzolas')
    leave()
    print('opened', name, note, 'chk', checksum(), flush=True)
mon('warp on')
wait('rajzolas', 90)
if mode=='make':
    leave()
    for n in names: make(n)
    mon('detach 8')
else:
    for n in names: openit(n)
mon('warp off')
s.sendall(b'quit\n'); time.sleep(1)
