# settings shared by the scripts: DISPNO = hidden display number, W = work folder (as seen in the box)
DISPNO=${DISPNO:-173}; W=$HOME/work/pythagoras-cad; S=~/oldcad-data
export WINEPREFIX=$W/pfx WINEDEBUG=-all WINEDLLOVERRIDES="mscoree,mshtml=;winemenubuilder.exe,winebrowser.exe=d"
