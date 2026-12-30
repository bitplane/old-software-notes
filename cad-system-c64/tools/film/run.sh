# inside the box, from the work folder that holds this in scripts/: bash scripts/run.sh SCRIPT.py ARGS  (hidden display 344, sandbox)
# OLDCAD = the workshop's folder; the work folder also holds cadv3.d64 (the program), roms/, voice/, letters.d64 and raw/
W=$(cd "$(dirname "$0")/.." && pwd); cd "$W" || exit 1
[ -S /tmp/.X11-unix/X344 ] || { setsid Xvfb :344 -screen 0 800x600x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & echo $! >xvfb.pid; sleep 2; }
exec timeout ${T:-500} "${OLDCAD:?}/tools/sandbox" --display 344 "$W" -- python3 -I "$W/scripts/$1" "${@:2}"
