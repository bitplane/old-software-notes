# inside the sandbox, next to VICE: runs "python3 SCRIPT ARGS" (a JSON list on unix socket scripts/mon.sock) and sends its output back
import socket, os, json, subprocess, sys
H=os.path.dirname(os.path.abspath(__file__)); P=H+'/mon.sock'
if os.path.exists(P): os.unlink(P)
s=socket.socket(socket.AF_UNIX); s.bind(P); s.listen(4)
while True:
    c,_=s.accept(); a=json.loads(c.makefile().readline())
    subprocess.run([sys.executable,'-u',H+'/'+a[0]]+a[1:],stdout=c.fileno(),stderr=c.fileno(),cwd=H+'/..'); c.close()
