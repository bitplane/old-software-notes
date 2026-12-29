#!/bin/bash
# build.sh : make the boot drive for Real 3D. From the workshop folder:
#   J=~/work/real-3d/amiga; mkdir -p $J; cp programs/real-3d/new/try/{build.sh,start.sh,stop.sh,drive.py,amiga.fs-uae,menu.sh,menuh.sh} $J/
#   bash $J/build.sh && tools/box timeout 60 bash $J/start.sh 159 && tools/box timeout 30 python3 $J/drive.py 159 sleep:8 185,241,1
#   tools/box timeout 30 bash $J/stop.sh
set -eu
J=$(cd "$(dirname "$0")" && pwd); X=programs/real-3d/original/x
mkdir -p "$J/sys/s" "$J/sys/Libs" "$J/results" "$J/shots"
# disk names have spaces and brackets: expand once into an array
one=("$X/"*"Disk 1 of 4"*/*-files); two=("$X/"*"Disk 2 of 4"*/*-files); three=("$X/"*"Disk 3 of 4"*/*-files); four=("$X/"*"Disk 4 of 4"*/*-files)
cp -r "${one[0]}/." "$J/sys/"
cp -r "${two[0]}/ABC" "${two[0]}/123..." "${three[0]}/Realfont" "${three[0]}/_abc" "$J/sys/Objects/"
cp -r "${two[0]}/orbits" "$J/sys/Animations/"
cp -r "${four[0]}/Textures2/." "$J/sys/Textures/"
cp shared/amiga/w1/emu/lite/Libs/math* "$J/sys/Libs/"
printf 'cd Real:\nstack 40000\nreal\n' > "$J/sys/s/startup-sequence"
# the boot drive is called Real:, which the program expects (the installer would make an assign)
sed -i 's/--hard_drive_0_label=SYS /--hard_drive_0_label=Real /' "$J/start.sh"
