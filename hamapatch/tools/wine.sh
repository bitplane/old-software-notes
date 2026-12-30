# runs inside tools/sandbox (HOME is WORK/home)
export WINEPREFIX=$PWD/wp WINEDEBUG=err+all,fixme-all WINEDLLOVERRIDES='winemenubuilder.exe=d;winebrowser.exe=d;mscoree=d;mshtml=d'
export LIBGL_ALWAYS_SOFTWARE=1 GALLIUM_DRIVER=llvmpipe LANG=en_US.UTF-8
if [ "$1" = init ]; then
  wineboot -u
  wine reg add 'HKCU\Software\Wine\X11 Driver' /v UseEGL /d N /f
  wine reg add 'HKCU\Software\Wine\X11 Driver' /v GrabPointer /d N /f
  wineserver -w
else
  cd $WINEPREFIX/drive_c/hama && { wine explorer /desktop=cad,1024x768 'C:\hama\hamaPatch.exe'; wineserver -w; }
fi
