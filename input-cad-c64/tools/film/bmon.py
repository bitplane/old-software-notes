# VICE binary monitor client (protocol 2)
import socket, struct, os, time
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class Mon:
    def __init__(s):
        for i in range(40):
            try: s.s=socket.create_connection(('127.0.0.1',6502),timeout=60); s.s.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1); s.id=1; s.ev=[]; s.cmd(0x81); return
            except (OSError,EOFError): time.sleep(1)
        raise SystemExit('no monitor')
    def rd(s,n):
        b=b''
        while len(b)<n:
            d=s.s.recv(n-len(b))
            if not d: raise EOFError
            b+=d
        return b
    def resp(s):
        h=s.rd(12); n,=struct.unpack('<I',h[2:6]); return h[6],h[7],struct.unpack('<I',h[8:12])[0],s.rd(n)
    def cmd(s,c,body=b''):
        s.id+=1; s.s.sendall(b'\x02\x02'+struct.pack('<IIB',len(body),s.id,c)+body)
        while True:
            t,e,i,b=s.resp()
            if i==s.id:
                if e: raise RuntimeError('cmd %02x error %02x'%(c,e))
                return b
            s.ev.append(t)
    def mem(s,a,z,bank=0): return s.cmd(1,struct.pack('<BHHBH',0,a,z,0,bank))[2:]
    def poke(s,a,d,bank=0): s.cmd(2,struct.pack('<BHHBH',0,a,a+len(d)-1,0,bank)+d)
    def go(s): s.ev=[]; s.cmd(0xaa)
    def wait(s):           # until the next stop (checkpoint)
        while 0x62 not in s.ev: s.ev.append(s.resp()[0])
        s.ev=[]
    def brk(s,a): return struct.unpack('<I',s.cmd(0x12,struct.pack('<HHBBBB',a,a,1,1,4,0))[:4])[0]
    def cond(s,n,x): x=x.encode(); s.cmd(0x22,struct.pack('<IB',n,len(x))+x)
    def unbrk(s,n): s.cmd(0x13,struct.pack('<I',n))
    def feed(s,b): s.cmd(0x72,bytes([len(b)])+b)
    def res(s,n,v): s.cmd(0x52,bytes([1,len(n)])+n.encode()+bytes([4])+struct.pack('<I',v))
    def pal(s):
        b=s.cmd(0x91,b'\1'); n,=struct.unpack('<H',b[:2]); o=[]; p=2
        for i in range(n): o.append(tuple(b[p+1:p+4])); p+=1+b[p]
        return o
    def disp(s):
        b=s.cmd(0x84,b'\1\0'); L,dw,dh,ox,oy,iw,ih,bpp,n=struct.unpack('<IHHHHHHBI',b[:21])
        return dw,dh,ox,oy,iw,ih,b[4+L:4+L+n] if L+4+n<=len(b) else b[-n:]
    def snap(s,f): f=(W+'/'+f).encode(); s.cmd(0x41,bytes([0,0,len(f)])+f)
    def undump(s,f): f=(W+'/'+f).encode(); s.cmd(0x42,bytes([len(f)])+f)
    def banks(s): return s.cmd(0x82)
