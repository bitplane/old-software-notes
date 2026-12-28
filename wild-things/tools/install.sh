#!/bin/sh
# install.sh - make the wine prefix, run the maker's setup and add the two runtime DLLs it lacks.
# Needs the display up (xvfb.sh). Takes about a minute. DLLS = folder with MSVBVM60.DLL and MFC42.DLL
# (default: the copies in the workshop's arcon folder, which is only read).
set -e
. "$(dirname "$(readlink -f "$0")")/env.sh"
ROOT="$TOOLS/../../../../.."
: "${DLLS:=$ROOT/programs/arcon/setup/x/arcon/out/DLLs}"
"$TOOLS/mkprefix.sh" > /dev/null
C="$WINEPREFIX/drive_c"
cp "$ROOT/programs/wild-things/original/wildthingssetup.exe" "$C/work/wtsetup.exe"
RUNDIR="$C/work" "$TOOLS/run.sh" 'C:\work\wtsetup.exe' > /dev/null
sleep 10
for i in 1 2 3 4; do "$TOOLS/ui.sh" click 610 530; sleep 3; done    # Next: welcome, read me, folder, start
sleep 12; "$TOOLS/ui.sh" click 607 530; sleep 5                      # Finish
[ -f "$C/WGWildThings/WildThings.exe" ] || { echo "setup did not finish" >&2; exit 1; }
$ISOLATE wineserver -k 2>/dev/null || true; sleep 2
S="$C/windows/syswow64"
cp "$DLLS/MSVBVM60.DLL" "$S/msvbvm60.dll"; cp "$DLLS/MFC42.DLL" "$S/mfc42.dll"
cd "$C/work"
for f in msvbvm60.dll MSCOMCTL.OCX COMDLG32.OCX CADEngine3.ocx SSLstBar.ocx IGThreed40.ocx; do
    $ISOLATE wine 'C:\windows\syswow64\regsvr32.exe' /s "C:\\windows\\syswow64\\$f" > /dev/null 2>&1 || echo "regsvr32 $f failed" >&2
done
$ISOLATE wineserver -w
echo "installed in $C/WGWildThings"
