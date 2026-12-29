# stop our sandbox (all inside it dies with it); "all" also stops our openbox and Xvfb
cd ~/work/a9cad
[ -f run.pid ] && kill $(cat run.pid) 2>/dev/null; rm -f run.pid
[ "${1-}" = all ] && { kill $(cat openbox.pid) 2>/dev/null; kill $(cat xvfb.pid) 2>/dev/null; rm -f openbox.pid xvfb.pid; }
sleep 2
