# runs in the sandbox: start the program, keep the sandbox alive until Wine ends
export LOCPATH=$W_/locale
wine 'C:\mkcad4\release4.exe' "$@"
wineserver -w
