#!/bin/bash
# runs inside tools/sandbox (HOME is WORK/home). $1 = size of the Wine desktop
export WINEPREFIX=$PWD/wp WINEDEBUG=-all WINEDLLOVERRIDES='winemenubuilder.exe=d;winebrowser.exe=d;mscoree=d;mshtml=d'
export LIBGL_ALWAYS_SOFTWARE=1 GALLIUM_DRIVER=llvmpipe LANG=en_US.UTF-8
cd "$WINEPREFIX/drive_c/mq" && { wine explorer /desktop=cad,${1:-1280x720} 'C:\mq\Metaseq.exe'; wineserver -w; }
