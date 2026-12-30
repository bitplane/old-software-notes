# tools/box bash run.sh SCRIPT.py [args]     (display 380)
cd "$(dirname "$(readlink -f "$0")")"; W=$PWD; D=380
started=
if [ ! -S /tmp/.X11-unix/X$D ]; then setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & started=$!; sleep 1; fi
LANG=C.UTF-8 timeout ${T:-520} ~/oldcad-data/tools/sandbox --display $D "$W" -- bash $W/inner.sh "$@"
[ -n "$started" ] && kill $started
