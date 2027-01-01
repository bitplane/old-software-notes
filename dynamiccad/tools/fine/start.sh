# start.sh : boot DynamicCAD from private floppy copies (run from the workshop folder, inside tools/box)
J=~/work/dynamiccad/amiga
bash $J/stop.sh >/dev/null 2>&1
bash $J/start.sh 472 --floppy_drive_count=3 --floppy_drive_speed=800 --floppy_drive_0=$J/disk1.adf --floppy_drive_1=$J/drive1.adf --floppy_drive_2=$J/disk2.adf >/dev/null || exit 1
sleep 20
