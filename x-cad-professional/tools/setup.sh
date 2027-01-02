#!/bin/bash
# setup.sh : drives for X-CAD Professional from the extracted disks, one folder per disk (XCAD3000, -2 ... -5).
W=$(cd "$(dirname "$0")" && pwd)
O=$PWD/programs/x-cad-professional/original/x
for i in 1 2 3 4 5 7; do
  d=$W/d$i; [ $i = 1 ] && d=$W/sys; mkdir -p "$d"
  for s in "$O"/*"Disk $i of 7"*/*-unadf "$O"/*"Disk $i of 7"*/*-files; do [ -d "$s" ] && cp -r "$s/." "$d/"; done
  chmod -R u+w "$d"
done
cp -rn "$W/d7/Demo-Drawings/." "$W/sys/drawings/"
# the shipped startup-sequence, with EndCli replaced by a start of the NTSC 2D program (as icon 2D_3000.NTSC does)
S="$W/sys/s/startup-sequence"
sed -i '/^EndCli/Id' "$S"
printf 'cd XCAD3000:\nStack 20000\nXCAD.NTSC\n' >> "$S"
