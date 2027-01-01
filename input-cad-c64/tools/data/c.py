import socket, os, subprocess, time, re, sys
W=os.path.expanduser('~/work/input-cad-c64'); os.chdir(W); env=dict(os.environ,DISPLAY=':452')
K=dict(RIGHT=0x1d,DOWN=0x11,LEFT=0x9d,UP=0x91,HOME=0x13,CLR=0x93,RET=0x0d,STOP=0x03,F1=0x85,F3=0x86,F5=0x87,F7=0x88,
 F2=0x89,F4=0x8a,F6=0x8b,STEP=0x5f,SPACE=0x20,DEL=0x14,UP_ARROW=0x5e,SH1=0x21,SH2=0x22,SH3=0x23,SH4=0x24,SH5=0x25,SH6=0x26,SH7=0x27,SH8=0x28,SH9=0x29,
 PLUS=0x2b,MINUS=0x2d,STAR=0x2a,DOT=0x2e,COMMA=0x2c,SHS=0xd3,SHE=0xc5,RVSON=0x12,RVSOFF=0x92)
def mon(*c):
    s=socket.socket(socket.AF_UNIX); s.settimeout(90); s.connect(W+'/scripts/mon.sock'); s.sendall('\n'.join(c).encode())
    s.shutdown(socket.SHUT_WR); out=b''
    while True:
        d=s.recv(65536)
        if not d: break
        out+=d
    s.close(); return out.decode(errors='replace')
def peek(a,n=1):
    o=mon('m %04x %04x'%(a,a+n-1)); b=[]
    for l in o.splitlines():
        m=re.search(r'>C:[0-9a-f]{4}\s+((?:[0-9a-f]{2}\s+){1,16})',l)
        if m: b+=[int(x,16) for x in m.group(1).split()]
    return bytes(b[:n])
def poke(a,data): mon('> %04x %s'%(a,' '.join('%02x'%x for x in data)))
def feed(code,pause=.12):
    mon('keybuf \\x%02x'%code)
    for i in range(300):
        time.sleep(.05)
        m=re.search(r':00c6\s+([0-9a-f]{2})',mon('m 00c6 00c6'))
        if m and m.group(1)=='00': break
    time.sleep(pause)
def k(*keys,pause=.12):
    "names, name*n, single characters"
    for a in keys:
        name,_,n=a.partition('*') if len(a)>1 else (a,'','')
        for i in range(int(n or 1)): feed(K[name] if name in K else ord(name.upper()),pause)
def t(s):
    for c in s: feed(ord(c.upper()))
def w(s): time.sleep(s)
def win():
    return subprocess.check_output(['xdotool','search','--name',r'VICE \(C64SC\)'],env=env,text=True).split()[0]
def shot(n):
    "VICE's own screenshot of the emulated picture (no window artefacts)"
    f=n if '/' in n else W+'/shots/%s.png'%n
    if os.path.exists(f): os.unlink(f)
    mon('warp off'); time.sleep(.7); mon('screenshot "%s" 2'%f); time.sleep(.2); mon('warp on')
    for i in range(40):
        if os.path.exists(f): break
        time.sleep(.1)
def sheet(names,out='out.png',tile='4x',geo='384x272+3+3'):
    subprocess.run(['montage','-label','%t','-geometry',geo,'-tile',tile]+['shots/%s.png'%n for n in names]+[out],env=env)
def screen(addr=0x400):
    "text screen as a string (screen codes to ascii)"
    b=peek(addr,1000)
    return '\n'.join(''.join(chr(64+c) if 1<=c<=26 else chr(c) if 32<=c<64 else ' ' for c in (x&0x7f for x in b[i:i+40])) for i in range(0,1000,40))
def cont():
    for p in os.listdir('/proc'):
        pass
def at(x,y):
    "put the live cursor at typed coordinates (x 1ac3, y 1ac7)"
    poke(0x1ac3,[x&255,x>>8]); poke(0x1ac7,[y&255,y>>8])
def pt(x,y): at(x,y); k('RET')
def screenaddr():
    mon('bank io'); d018=peek(0xd018)[0]; dd00=peek(0xdd00)[0]; mon('bank cpu')
    return (3-(dd00&3))*0x4000+(d018>>4)*0x400
def scr():
    a=screenaddr(); mon('bank ram'); s=screen(a); mon('bank cpu'); return s
def fresh():
    mon('undump "%s/base.vsf"'%W); mon('warp on'); mon('attach "%s/data.d64" 8'%W); time.sleep(.6)
def waitfor(word,n=60):
    for i in range(n):
        if word in scr(): return True
        time.sleep(.5)
    raise RuntimeError('screen never showed '+word+': '+scr()[:400])
def setpos(x,y):
    "before entering a mode: live cursor and last point"
    X=[x&255,x>>8]; Y=[y&255,y>>8]; poke(0x1ac3,X+X); poke(0x1ac7,Y+Y)
