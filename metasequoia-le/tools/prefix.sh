# once: runs INSIDE tools/sandbox. Makes a Wine prefix and unpacks nothing (copy the program to wp/drive_c/mq first)
export WINEPREFIX=$PWD/wp WINEDEBUG=-all
wineboot -u
wine reg add 'HKCU\Software\Wine\X11 Driver' /v UseEGL /d N /f
wine reg add 'HKCU\Software\Wine\X11 Driver' /v GrabPointer /d N /f
wineserver -w
