# Runs inside the sandbox. Reads monitor commands (one request per line, ';' separates commands) from the FIFO
# WORK/mon.in, sends them to VICE's remote monitor, resumes the machine with "x", writes the reply to WORK/mon.out.
import os, socket, sys, time, re
W = sys.argv[1]; fifo = W + '/mon.in'
if not os.path.exists(fifo): os.mkfifo(fifo)
sock = None
def prompt():
    buf = b''
    while not re.search(rb'\(C:\$[0-9a-f]{4}\) $', buf):
        d = sock.recv(65536)
        if not d: raise OSError('closed')
        buf += d
    # VICE also prints a prompt on entering the monitor: take whatever follows too
    sock.settimeout(0.06)
    try:
        while True:
            d = sock.recv(65536)
            if not d: break
            buf += d
    except socket.timeout: pass
    sock.settimeout(90)
    return buf.decode('latin1')
while True:
    with open(fifo) as f:
        for line in f:
            seq, _, cmds = line.rstrip('\n').partition(' ')
            out = ''
            try:
                if sock is None:
                    sock = socket.create_connection(('127.0.0.1', 6510), timeout=90)
                for c in cmds.split(';'):
                    sock.sendall(c.encode() + b'\n'); out += prompt()
                sock.sendall(b'x\n')
            except OSError as e:
                out = 'ERR %s' % e
                if sock: sock.close()
                sock = None
            with open(W + '/mon.tmp', 'w') as o: o.write(seq + '\n' + out)
            os.rename(W + '/mon.tmp', W + '/mon.out')
