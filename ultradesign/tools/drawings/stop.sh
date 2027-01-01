W=~/work/ultradesign/amiga
for p in fsuae xvfb; do [ -f "$W/$p.pid" ] && kill "$(cat "$W/$p.pid")" 2>/dev/null; rm -f "$W/$p.pid"; sleep 2; done; echo stopped
