#!/bin/bash
# inside the sandbox
wine reg add 'HKCU\Software\Wine\X11 Driver' /v GrabPointer /t REG_SZ /d N /f >/dev/null 2>&1
wine reg add 'HKCU\Software\Wine\X11 Driver' /v UseEGL /t REG_SZ /d N /f >/dev/null 2>&1
cd "$WINEPREFIX/drive_c/Program Files (x86)/DesignSoft/myHouse v9 Demo"; wine myhouse.exe >/dev/null 2>&1; wineserver -w
