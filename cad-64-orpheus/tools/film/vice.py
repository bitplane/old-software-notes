# Steps Hi-Eddi Plus in VICE through the binary monitor, one KERNAL interrupt (1/60 s) at a time. Runs inside tools/sandbox.
import socket,struct,time,zlib,pickle,math,os,sys
W=os.environ.get('WORKD') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M={0:'del',1:'ret',2:'right',3:'f7',4:'f1',5:'f3',6:'f5',7:'down',40:'+',43:'-',44:'.',45:':',46:'@',47:',',49:'*',50:';',51:'home',53:'=',54:'uparrow',55:'/',57:'leftarrow',60:'space',63:'stop',8:'3',9:'w',10:'a',11:'4',12:'z',13:'s',14:'e',16:'5',17:'r',18:'d',19:'6',20:'c',21:'f',22:'t',23:'x',24:'7',25:'y',26:'g',27:'8',28:'b',29:'h',30:'u',31:'v',32:'9',33:'i',34:'j',35:'0',36:'m',37:'k',38:'o',39:'n',41:'p',42:'l',56:'1',59:'2',62:'q'}
K={v:k for k,v in M.items()}
P={'del':20,'ret':13,'right':29,'down':17,'f1':133,'f3':134,'f5':135,'f7':136,'home':19,'space':32,'uparrow':94,'leftarrow':95,'stop':3}
class Vice:
    def __init__(s,port=6502):
        for i in range(200):
            try: s.s=socket.create_connection(('127.0.0.1',port)); break
            except OSError: time.sleep(.2)
        s.s.settimeout(120); s.s.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1); s.b=b''; s.id=1; s.mods=0; s.held=None; s.fire=0; s.n=0; s.rec=None; s.cp=None; s.pos=None; s.last=None
    def rd(s,n):
        while len(s.b)<n:
            s.s.setsockopt(socket.IPPROTO_TCP,socket.TCP_QUICKACK,1); d=s.s.recv(1<<20); s.s.setsockopt(socket.IPPROTO_TCP,socket.TCP_QUICKACK,1)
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
    def start(s): s.cmd(0x12,struct.pack('<HHBBBBB',0xea7e,0xea7e,1,1,4,0,0))
    def go(s):
        s.id+=1; s.s.sendall(struct.pack('<BBIIB',2,2,0,s.id,0xaa))
        while 1:
            t,e,i,d=s.pkt()
            if t==0x62: s.pc=struct.unpack('<H',d[:2])[0]; return s.pc
    def tick(s,n=1):
        for _ in range(n):
            while s.go()==0x82e: s.idl=1; s.cmd(0x13,s.ck)
            s.n+=1
            if s.fire: s.put(0xcb,1)
            elif s.held is not None: s.put(0xcb,s.held)
            if s.mods: s.put(0x28d,s.mods)
            if s.pos: s._poke()
            if s.rec is not None and s.n%2==0: s.grab()
    def idle(s,most=6000):   # until the program is back in its main loop
        s.idl=0; n=0; s.ck=s.cmd(0x12,struct.pack('<HHBBBBB',0x82e,0x82e,1,1,4,0,0))[:4]
        while not s.idl and n<most: s.tick(); n+=1
        if not s.idl: s.cmd(0x13,s.ck); print('never idle')
        return n
    def _poke(s):
        x,y=s.pos; x=int(round(x))+14; y=int(round(y))+40; hi=x>>8
        s.put(0x23,y,x&255,hi); d=s.get(0xd010)[0]&0xfc|(3 if hi else 0); s.put(0xd000,x&255,y,x&255,y); s.put(0xd010,d)
    def xy(s): d=s.get(0x23,3); return d[1]+256*d[2]-14,d[0]-40
    def disp(s):
        d=s.cmd(0x84,b'\x01\x00'); hl=struct.unpack('<I',d[:4])[0]; w,h,xo,yo,iw,ih=struct.unpack('<6H',d[4:16]); return w,h,xo,yo,iw,ih,d[4+hl+4 if 0 else len(d)-w*h:]
    def crop(s):
        w,h,xo,yo,iw,ih,b=s.disp(); xo-=32; yo-=35; return b''.join(b[(yo+r)*w+xo:(yo+r)*w+xo+384] for r in range(272)),384,272
    def grab(s):
        b,s.iw,s.ih=s.crop(); z=zlib.compress(b,1) if b!=s.last else b''; s.last=b
        s.rec.write(struct.pack('<I',len(z))+z); s.frames+=1
    def record(s,f): s.rec=open(f,'wb'); s.frames=0; s.last=None
    def shot(s,name,pal=None):
        from PIL import Image
        b,w,h=s.crop(); im=Image.frombytes('P',(w,h),b); im.putpalette(PAL); im.convert('RGB').resize((w*2,h*2),0).save(f'{W}/shots/{name}.png')
    def key(s,k,mods=0,hold=6,gap=10,ch=None):   # one key press; mods 1 shift 2 C= 4 ctrl
        p=s.pos; s.pos=None; 
        c=ch if ch is not None else P.get(k) or ord(k.upper())
        s.mods=mods; s.tick(3 if mods else 0); s.held=K[k]; s.tick(1); s.put(0x277,c); s.put(0xc6,1); s.tick(hold); s.held=None; s.tick(2); s.mods=0; s.tick(gap); s.pos=p
    def type(s,t,gap=7):
        for ch in t: s.key({' ':'space'}.get(ch,ch.lower()),gap=gap)
    def press(s,hold=8,mods=0,gap=8): # fire
        s.mods=mods; s.fire=1; s.tick(hold); s.fire=0; s.mods=0; s.tick(gap)
    def move(s,x,y,t=None,bow=.04):  # glide at a human pace, seconds
        x0,y0=s.pos or s.xy(); L=math.hypot(x-x0,y-y0)
        if t is None: t=.35+L/150
        n=max(2,int(t*60)); s.pos=(x0,y0)
        for i in range(1,n+1):
            u=i/n; e=u*u*u*(10-15*u+6*u*u); b=math.sin(math.pi*e)*bow*(1 if s.n%4<2 else 1)
            s.pos=(min(319,max(0,x0+(x-x0)*e-(y-y0)*b)),min(199,max(0,y0+(y-y0)*e+(x-x0)*b))); s.tick()
        s.pos=(x,y); s.tick(4)
    def dump(s,n): f=f'{W}/snap/{n}.vsf'.encode(); s.cmd(0x41,b'\1\0'+bytes([len(f)])+f)
    def undump(s,n):
        f=f'{W}/snap/{n}.vsf'.encode(); s.cmd(0x42,bytes([len(f)])+f); s.pos=None
    def quit(s):
        try: s.cmd(0xbb)
        except Exception: pass
PAL=sum([list(bytes.fromhex(c)) for c in '000000 ffffff 813338 75cec8 8e3c97 56ac4d 2e2c9b edf171 8e5029 553800 c46c71 4a4a4a 7b7b7b a9ff9f 706deb b2b2b2'.split()],[])
