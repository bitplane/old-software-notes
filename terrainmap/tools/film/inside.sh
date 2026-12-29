# runs in the sandbox: takes commands from tools/fifo so the program and Notepad share one wineserver
export WINEPREFIX=$PWD/wineprefix WINEARCH=win64 WINEDEBUG=-all WINEDLLOVERRIDES="winebrowser.exe=d;winemenubuilder.exe=d;mscoree=;mshtml="
wine reg add 'HKCU\Software\Wine\X11 Driver' /v GrabPointer /d N /f >/dev/null 2>&1
wineserver -w
T=$WINEPREFIX/drive_c/tmap; cd $T
setsid wine explorer /desktop=tm,960x540 >/dev/null 2>&1 </dev/null &
exec 7<>$HOME/../tools/fifo
while read -r -u 7 cmd; do
  case $cmd in
    tmap) wine explorer /desktop=tm,960x540 'C:\tmap\TMAP.EXE' >/dev/null 2>&1 7>&- </dev/null & ;;
    pad\ *) wine explorer /desktop=tm,960x540 notepad "C:\\tmap\\${cmd#pad }" >/dev/null 2>&1 7>&- </dev/null & ;;
    kill) wineserver -k 7>&- ;;
    quit) wineserver -k; break ;;
    *) eval "$cmd" & ;;
  esac
done
