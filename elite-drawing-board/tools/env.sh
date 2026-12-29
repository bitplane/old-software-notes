# shared settings; source from a script in this folder
H=$(dirname "$(readlink -f "${BASH_SOURCE[0]}")"); W=${EDB_WORK:-$HOME/work/elite-drawing-board}; SHOP=${EDB_SHOP:-$(readlink -f "$H/../../../../..")}
D=${EDB_DISPLAY:-115}
export WINEPREFIX="$W/wineprefix" WINEDEBUG=${EDB_WINEDEBUG:--all}
export WINEDLLOVERRIDES="winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml="
source "$SHOP/shared/tools/hidden-display.sh"
