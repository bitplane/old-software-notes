# in the box: bash run.sh SCRIPT.py [args]   (display 387). W = this folder.
cd "$(dirname "$(readlink -f "$0")")"; W=$PWD; D=387; X=
if ! [ -S /tmp/.X11-unix/X$D ]; then setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & X=$!; sleep 1.5; fi
LANG=C.UTF-8 timeout ${T:-500} ${SHOP:-~/oldcad-data}/tools/sandbox --display $D "$W" -- bash $W/inner.sh "$@"
echo "rc $?"; [ -n "$X" ] && kill $X 2>/dev/null
