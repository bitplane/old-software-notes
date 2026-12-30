# Steps GEOS 64 in VICE through the binary monitor, one screen interrupt (PAL, 1/50 s) at a time. Runs inside tools/sandbox.
import socket,struct,time,zlib,math,os,subprocess
W=os.environ.get('WORKD') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAL=sum([list(bytes.fromhex(c)) for c in '000000 ffffff 813338 75cec8 8e3c97 56ac4d 2e2c9b edf171 8e5029 553800 c46c71 4a4a4a 7b7b7b a9ff9f 706deb b2b2b2'.split()],[])
FPS=50.125
class Vice:
    def __init__(s,port=6502):
        for i in range(200):
            try: s.s=socket.create_connection(('127.0.0.1',port)); break
            except OSError: time.sleep(.2)
        s.s.settimeout(120); s.s.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1); s.b=b''; s.id=1
        s.n=0; s.rec=None; s.pos=None; s.last=None; s.cp=None; s.out=0.; s.frames=0
    def rd(s,n):
        while len(s.b)<n:
            d=s.s.recv(1<<20)
            if not d: raise EOFError
            s.b+=d
        r,s.b=s.b[:n],s.b[n:]; return r
    def pkt(s):
        h=s.rd(12); l=struct.unpack('<I',h[2:6])[0]; return h[6],h[7],struct.unpack('<I',h[8:12])[0],s.rd(l)
    def cmd(s,c,body=b''):
        s.id+=1; s.s.sendall(struct.pack('<BBIIB',2,2,len(body),s.id,c)+body)
        while 1:
            t,e,i,d=s.pkt()
            if i==s.id:
                if e: raise RuntimeError('cmd %x error %x'%(c,e))
                return d
    def get(s,a,n=1): return s.cmd(1,struct.pack('<BHHBH',0,a,a+n-1,0,0))[2:]
    def put(s,a,*v): s.cmd(2,struct.pack('<BHHBH',0,a,a+len(v)-1,0,0)+bytes(v))
    def watch(s):   # stop on every acknowledge of the screen interrupt
        s.cp=s.cmd(0x12,struct.pack('<HHBBBBB',0xd019,0xd019,1,1,2,0,0))[:4]
    def unwatch(s):
        if s.cp: s.cmd(0x13,s.cp); s.cp=None
    def go(s):
        s.id+=1; s.s.sendall(struct.pack('<BBIIB',2,2,0,s.id,0xaa))
        while 1:
            t,e,i,d=s.pkt()
            if t==0x62: return struct.unpack('<H',d[:2])[0]
    def run(s,sec):  # let it run freely (warp) for wall-clock seconds, nothing recorded
        had=s.cp is not None; s.unwatch()
        s.id+=1; s.s.sendall(struct.pack('<BBIIB',2,2,0,s.id,0xaa)); time.sleep(sec)
        s.cmd(0x81)
        if had: s.watch()
    def tick(s,n=1):
        for _ in range(n):
            if s.cp is None: s.watch()
            s.go(); s.n+=1
            if s.pos: s._poke()
            if s.rec is not None:
                s.out+=1
                if int(s.out*30/FPS)+1>s.frames: s.grab()
    def _poke(s):
        x,y=s.pos; x=int(round(x)); y=int(round(y))
        new=bytes([x&255,x>>8,y])
        if s.get(0x3a,3)!=new:
            s.put(0x3a,*new); s.put(0x39,s.get(0x39)[0]|0x40)
    def xy(s): d=s.get(0x3a,3); return d[0]+256*d[1],d[2]
    def disp(s):
        d=s.cmd(0x84,b'\x01\x00'); hl=struct.unpack('<I',d[:4])[0]; w,h,xo,yo,iw,ih=struct.unpack('<6H',d[4:16]); return w,h,xo,yo,d[len(d)-w*h:]
    def crop(s):   # 384x272; screen pixel (0,0) is at (32,35)
        w,h,xo,yo,b=s.disp(); xo-=28; yo-=35; return b''.join(b[(yo+r)*w+xo:(yo+r)*w+xo+384] for r in range(272))
    def grab(s):
        b=s.crop(); z=zlib.compress(b,1) if b!=s.last else b''; s.last=b
        s.rec.write(struct.pack('<I',len(z))+z); s.frames+=1
    def image(s,box=None,scale=3):
        from PIL import Image
        im=Image.frombytes('P',(384,272),bytes(c&15 for c in s.crop())); im.putpalette(PAL); im=im.convert('RGB')
        im=im.crop(box or (32,35,352,235)); return im.resize((im.width*scale,im.height*scale),0)
    def shot(s,name,box=None,scale=3): s.image(box,scale).save(f'{W}/shots/{name}.png')
    # ---- the hand
    def move(s,x,y,t=None,bow=.05,speed=170):
        x0,y0=s.pos or s.xy(); L=math.hypot(x-x0,y-y0)
        if L<.5: s.pos=(x,y); s.tick(2); return
        if t is None: t=.22+L/speed
        n=max(3,int(t*FPS)); s.pos=(x0,y0); b=bow if L>30 else 0
        for i in range(1,n+1):
            u=i/n; e=u*u*u*(10-15*u+6*u*u); k=math.sin(math.pi*e)*b
            s.pos=(min(319,max(0,x0+(x-x0)*e-(y-y0)*k)),min(199,max(0,y0+(y-y0)*e+(x-x0)*k))); s.tick()
        s.pos=(x,y); s.tick(3)
    def button(s,down):   # what the joystick driver does when fire changes: GEOS's mouseData and pressFlag
        s.put(0x8505,0 if down else 0x80); s.put(0x39,s.get(0x39)[0]|0x20)
    def press(s,hold=6,gap=6): s.button(True); s.tick(hold); s.button(False); s.tick(gap)
    def click(s,x,y,t=None,hold=4,gap=8,bow=.05): s.move(x,y,t,bow); s.tick(9); s.press(hold,gap)
    def dclick(s,x,y,gap=20): s.move(x,y); s.press(4,5); s.press(4,gap)
    def xdo(s,*a): return subprocess.run(['xdotool',*a],capture_output=True,text=True).stdout
    def key(s,ch,gap=7):   # into GEOS's own key queue ($87DA, tail $87D8), as its keyboard scan does
        i=s.get(0x87d8)[0]&15; s.put(0x87da+i,ord(ch)); s.put(0x87d8,(i+1)&15); s.put(0x39,s.get(0x39)[0]|0x80); s.tick(gap)
    def focus(s):
        w=s.xdo('search','--name',r'VICE \(C64SC\)').split(); print('win',w); s.xdo('windowfocus',w[-1])
    def type(s,t,gap=7):
        for ch in t: s.key(ch,gap)
    def dump(s,n): f=f'{W}/snap/{n}.vsf'.encode(); s.cmd(0x41,b'\1\1'+bytes([len(f)])+f)
    def undump(s,n):
        f=f'{W}/snap/{n}.vsf'.encode(); s.cmd(0x42,bytes([len(f)])+f); s.pos=None
    def quit(s):
        try: s.cmd(0xbb)
        except Exception: pass
