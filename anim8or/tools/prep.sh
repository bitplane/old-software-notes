# once: make the prefix (in the sandbox), put the program in C:\Anim8or, turn EGL off
. $HOME/work/anim8or/t/lib.sh
i686-w64-mingw32-gcc -O1 -o $W/t/wins.exe $W/t/wins.c -luser32 2>&1 | head -5
bash $W/t/up.sh
run prep 'export WINEDLLOVERRIDES="winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml="; wineboot -i; mkdir -p $WINEPREFIX/drive_c/Anim8or $WINEPREFIX/drive_c/a8; cp $HOME/../prog/* $WINEPREFIX/drive_c/Anim8or/; wine reg add "HKCU\Software\Wine\X11 Driver" /v UseEGL /d N /f; wineserver -k; echo PREPDONE'
for i in $(seq 100); do grep -q PREPDONE $W/cmd/prep.log 2>/dev/null && break; sleep 1; done
tail -3 $W/cmd/prep.log; ls $W/wp/drive_c/Anim8or; freeze
