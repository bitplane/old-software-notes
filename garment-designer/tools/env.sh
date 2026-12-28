# source this. Work folder and display for Garment Designer. Override GD_WORK / GD_DISPLAY if wanted.
export GD_WORK=${GD_WORK:-$HOME/tmp/oc-try-garment-designer}
export GD_DISPLAY=${GD_DISPLAY:-2500}
GD_ORIG=${GD_ORIG:-$HOME/tmp/oldcad-data/programs/garment-designer/original}
source $HOME/tmp/oldcad-data/shared/tools/hidden-display.sh
export DISPLAY=:$GD_DISPLAY
export WINEPREFIX=$GD_WORK/wineprefix
export WINEDEBUG=-all
export WINEDLLOVERRIDES="winemenubuilder.exe=d;mscoree=d;mshtml=d;winebrowser.exe=d"
