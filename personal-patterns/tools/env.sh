W=$HOME/tmp/oc-try-personal-patterns
source $HOME/tmp/oldcad-data/shared/tools/hidden-display.sh
export WINEPREFIX=$W/wine DISPLAY=:2530 WINEDEBUG=-all
export WINEDLLOVERRIDES='winemenubuilder.exe=d;winebrowser.exe=d;mscoree=;mshtml='
export CUPS_SERVER=/nonexistent
