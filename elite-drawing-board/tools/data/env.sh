# shared settings; source from a script in this folder
H=$(dirname "$(readlink -f "${BASH_SOURCE[0]}")"); W=~/work/elite-drawing-board; SHOP=${EDB_SHOP:-$HOME/tmp/oldcad-data}
D=489
export WINEPREFIX="$W/wineprefix" WINEDEBUG=${EDB_WINEDEBUG:--all}
export WINEDLLOVERRIDES="winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml="
source "$SHOP/shared/tools/hidden-display.sh"
