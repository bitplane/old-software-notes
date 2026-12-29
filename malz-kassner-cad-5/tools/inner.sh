# runs in the sandbox: start the program (or whatever is given), keep the sandbox alive until Wine ends
export LOCPATH=$W_/locale
cd "$WINEPREFIX/drive_c/${DIRC:-mkcad5}" || exit 1
if [ $# -eq 0 ]; then wine 'C:\mkcad5\mkcad5.exe'; else wine "$@"; fi
wineserver -w
