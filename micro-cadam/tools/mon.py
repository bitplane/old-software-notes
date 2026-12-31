# mon.py CMD...  send monitor commands and print the answers (VM left paused)
import socket,sys,os,time,re
s=socket.socket(socket.AF_UNIX); s.connect(os.path.expanduser('~/work/micro-cadam/mon.sock')); s.settimeout(10)
def w():
    b=b''
    while not b.rstrip().endswith(b'(qemu)'): b+=s.recv(65536)
    return re.sub(r'\x1b\[[0-9;]*[A-Za-z]','',b.decode(errors='replace'))
w()
for c in sys.argv[1:]:
    s.sendall((c+'\n').encode()); r=w().split('\n'); print('\n'.join(x for x in r[1:-1] if x.strip()))
