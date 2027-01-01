# inside the sandbox: unix socket scripts/mon.sock -> one kept connection to the VICE remote monitor
import socket, os, re, time
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'mon.sock')
if os.path.exists(P): os.unlink(P)
s=socket.socket(socket.AF_UNIX); s.bind(P); s.listen(4)
m=None
def drain():
    m.settimeout(.02)
    try:
        while m.recv(65536): pass
    except OSError: pass
while True:
    c,_=s.accept(); out=b''
    try:
        cmds=c.recv(65536).decode()
        if m is None: m=socket.create_connection(('127.0.0.1',6510),timeout=20)
        drain(); m.settimeout(30); m.sendall(b'r\n'); buf=b''
        while not re.search(rb'ADDR[\s\S]*\(C:\$[0-9a-f]{4}\) $',buf):
            d=m.recv(65536)
            if not d: break
            buf+=d
        for line in cmds.splitlines():
            drain(); m.settimeout(30); m.sendall((line+'\n').encode()); buf=b''
            while not re.search(rb'\(C:\$[0-9a-f]{4}\) $',buf):
                d=m.recv(65536)
                if not d: break
                buf+=d
            out+=buf
        drain(); m.sendall(b'x\n')
    except Exception as e: out+=str(e).encode(); m=None
    try: c.sendall(out); c.close()
    except OSError: pass
