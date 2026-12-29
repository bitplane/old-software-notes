# Settings for the other scripts. Override TM_WORK (work folder with unpack/) and TM_DISPLAY.
export W=${TM_WORK:-$HOME/tmp/oc-try-terrainmap}
export D=${TM_DISPLAY:-2740}
export WINEPREFIX=$W/wineprefix WINEARCH=win64 WINEDEBUG=-all
export WINEDLLOVERRIDES="winebrowser.exe=d;mscoree=;mshtml="
TOOLS=$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")
source "${OLDCAD:-$TOOLS/../../../../..}/shared/tools/hidden-display.sh"
export DISPLAY=:$D
mkdir -p "$W/pids" "$W/shots" "$W/home"
