# runs inside the sandbox: unix socket <work>/ex/mon.sock -> VICE remote monitor
import socket, os, time, sys
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'mon.sock')
if os.path.exists(P): os.unlink(P)
s=socket.socket(socket.AF_UNIX); s.bind(P); s.listen(4)
while True:
    c,_=s.accept()
    try: cmds=c.recv(65536).decode()
    except OSError: continue
    try:
        m=socket.create_connection(('127.0.0.1',6510),timeout=5); m.settimeout(.4)
        out=b''
        for line in cmds.splitlines()+['x']:
            m.sendall((line+'\n').encode())
            try:
                while True:
                    d=m.recv(65536)
                    if not d: break
                    out+=d
                    if out.rstrip().endswith(b')') or line=='x': break
            except socket.timeout: pass
        m.close()
    except Exception as e: out=str(e).encode()
    try: c.sendall(out); c.close()
    except OSError: pass
