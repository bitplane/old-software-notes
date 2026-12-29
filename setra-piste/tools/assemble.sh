# once: unpack the demo into the prefix (its Setup.exe crashes under wine 11). Installer copied to $W/unpack first.
set -eu; . "$(dirname "$0")/env.sh"
cd "$W/unpack"
7z x -y -odisk Piste5Demo_Setup.exe >/dev/null
unshield -d files x disk/Disk1/data1.cab >"$W/unshield.log"
F=$W/unpack/files; P=$W/wine/drive_c/Piste; mkdir -p "$P"
cp -r "$F/ExeLimite/." "$F/App_Executables/." "$F/App_NoSelfReg_DLLs/DFORMD.DLL" "$F/App_NoSelfReg_DLLs/msvcp60.dll" \
      "$F/App_NoSelfReg_DLLs/wintab32.dll" "$F/App_Self_Reg_DLLs/d2hPopup.ocx" "$P/"
