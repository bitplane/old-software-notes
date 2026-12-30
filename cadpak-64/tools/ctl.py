# runs INSIDE the sandbox: starts x64sc and relays its remote monitor to a unix socket in the work folder
import socket,subprocess,sys,os,time,threading,re
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S=W+'/mon.sock'
p=subprocess.Popen(sys.argv[1:],stdout=open(W+'/vice.log','w'),stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL)
try: os.unlink(S)
except OSError: pass
srv=socket.socket(socket.AF_UNIX); srv.bind(S); srv.listen(4); srv.settimeout(2)
def readp(c):
    b=b''
    while not re.search(rb'\(C:\$[0-9a-f]{4}\) $',b):
        d=c.recv(65536)
        if not d: break
        b+=d
    return b
c=None
def drain():
    c.settimeout(0.01)
    try:
        while c.recv(65536): pass
    except OSError: pass
    c.settimeout(90)
while p.poll() is None:
    try: u,_=srv.accept()
    except socket.timeout: continue
    out=b''
    try:
        u.settimeout(30); cmds=u.makefile('r').readline().rstrip('\n').split('\x1f')
        if c is None: c=socket.create_connection(('127.0.0.1',6510),timeout=90)
        drain()
        for k in cmds:
            c.sendall(k.encode('latin1')+b'\n'); out+=readp(c)
        c.sendall(b'x\n')
    except OSError as e:        # keep the monitor connection: VICE loops for ever on a closed one
        out+=('ERR %r'%e).encode()
    try: u.sendall(out)
    except OSError: pass
    u.close()
