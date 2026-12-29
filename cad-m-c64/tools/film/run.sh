#!/bin/bash
# tools/box bash run.sh SCRIPT.py [args]   starts VICE and the script beside it, in one sandbox; both end together
W=${W:-~/work/cad-m-c64}; cd $W   # the work folder, by its path in the box
[ -S /tmp/.X11-unix/X339 ] || { setsid Xvfb :339 -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & echo $! >xvfb.pid; sleep 1.5; }
T=${T:-600}; export P=${P:-6502}
LANG=C.UTF-8 timeout $T ${WORKSHOP:?set to the workshop folder}/tools/sandbox --display 339 $W -- env VOPT="${VOPT:-}" bash scripts/inner.sh "$@"
