# make the prefix, then cut every link to home folders and the Z: drive (run inside tools/box)
cd ~/work/epanet-2
timeout 300 scripts/wine.sh bash -c "wineboot -i; wineserver -w" >boot.log 2>&1; echo boot $?
find prefix/drive_c/users -type l | while IFS= read -r l; do rm -- "$l"; mkdir -- "$l"; done
[ -L prefix/dosdevices/z: ] && rm -- prefix/dosdevices/z:
ls -l prefix/dosdevices; find prefix/drive_c/users -type l | wc -l
