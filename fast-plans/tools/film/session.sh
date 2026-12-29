#!/bin/bash
# inside the sandbox
wine reg add 'HKCU\Software\Wine\X11 Driver' /v GrabPointer /t REG_SZ /d N /f >/dev/null 2>&1
cd "$WINEPREFIX/drive_c/Fast Plans61"; wine fp61.exe >/dev/null 2>&1; wineserver -w
