# boot.sh [DISK] - start VICE (stopping a former one from vice.pid), wait for the main menu, enter the editor.
cd ${W:-$HOME/work/giga-cad}; g="python3 scripts/g.py"
DISPLAY=:${D:-158} xdotool keyup Alt_L keyup Control_L keyup Shift_L 2>/dev/null
[ -f vice.pid ] && kill $(cat vice.pid) 2>/dev/null; sleep 2
bash scripts/start.sh "$@"; sleep 6; $g mon:'warp on' w:45; $g still
