# inside the sandbox: each line written to the fifo goes to VICE's remote monitor (one connection, kept open),
# then "x" lets the machine run on
import os, socket, sys, time
f = sys.argv[1]
if os.path.exists(f): os.unlink(f)
os.mkfifo(f)
s = None
def answer():
    out = b''; end = time.time() + 8
    while time.time() < end:
        try:
            d = s.recv(4096)
            if not d: raise OSError('closed')
            out += d
        except socket.timeout:
            if out: break
    return out.decode('latin1')
while True:
    with open(f) as h:
        for line in h:
            try:
                if s is None:
                    s = socket.create_connection(('127.0.0.1', 6510), timeout=10); s.settimeout(.3)
                s.sendall(line.rstrip('\n').encode() + b'\n')
                print(answer(), flush=True)
                s.sendall(b'x\n'); time.sleep(.3)
            except OSError as e:
                print('relay', e, flush=True)
                if s: s.close()
                s = None
