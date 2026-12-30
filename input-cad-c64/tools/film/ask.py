# ask.py SCRIPT ARGS... : have the relay run it inside the sandbox
import socket, os, json, sys
s=socket.socket(socket.AF_UNIX); s.connect(os.path.expanduser('~/work/input-cad-c64/scripts/mon.sock')); s.sendall((json.dumps(sys.argv[1:])+'\n').encode())
while True:
    d=s.recv(65536)
    if not d: break
    sys.stdout.write(d.decode(errors='replace')); sys.stdout.flush()
