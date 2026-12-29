# stop only what start.sh started. stop.sh [all]  (all = also the Xvfb)
cd ~/work/zpcad-atari
p=$(cat sandbox.pid); kill $p 2>/dev/null; sleep 2; kill -0 $p 2>/dev/null && kill -9 $p
[ "$1" = all ] && kill $(cat xvfb.pid) 2>/dev/null; sleep 1
pgrep -af 'oc-try-zpcad-atari|Xvfb :129' | cut -c1-90 || echo nothing left
