W=~/work/madori
export WINEPREFIX=$W/wp WINEDEBUG=-all
bash $W/scripts/stop.sh
"${WORKSHOP:?set to the workshop folder}"/tools/sandbox $W -- bash -c '/opt/wine-stable/bin/wine reg add "HKCU\\Software\\Wine\\X11 Driver" /v GrabPointer /d N /f; /opt/wine-stable/bin/wine reg add "HKCU\\Software\\Wine\\X11 Driver" /v Managed /d N /f; /opt/wine-stable/bin/wineserver -w'
