# fresh prefix, no links to home or Z:, program copied from the try job (read only), registry setting
W=$(cd "$(dirname "$0")/.." && pwd); cd "$W"
src=${1:?give the drive_c folder of an installed copy}
. "$(cat ws)/shared/tools/hidden-display.sh"; hidden_ready 317
timeout 600 scripts/wine.sh bash -c "wineboot -i; wine reg add 'HKCU\\Software\\Wine\\X11 Driver' /v GrabPointer /d N /f; wineserver -w" >boot.log 2>&1; echo boot $?
find prefix/drive_c/users -type l | while IFS= read -r l; do rm -- "$l"; mkdir -- "$l"; done
[ -L prefix/dosdevices/z: ] && rm -- prefix/dosdevices/z:
p=$(ls -d "$src/Program Files (x86)/EPANET2"); cp -r "$p" "prefix/drive_c/Program Files (x86)/"
mkdir -p prefix/drive_c/FARM
ls "prefix/drive_c/Program Files (x86)/EPANET2"; ls "$src/windows" | grep -i ini; ls -l prefix/dosdevices
