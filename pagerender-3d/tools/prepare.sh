#!/bin/bash
# prepare.sh : from the workshop folder (in or out of the box; it only copies). Makes
# ~/work/pagerender-3d/amiga with PageRender3D's disk 1 as SYS: and our own startup-sequence.
set -e
J=$HOME/work/pagerender-3d/amiga; [ "$(uname -n)" = pc ] && J=$HOME/work/pagerender-3d/amiga
H=programs/pagerender-3d/new/notes/tools
O="programs/pagerender-3d/original/x/PageRender3D (1989)(-)(Disk 1 of 2)/PageRender3D (1989)(-)(Disk 1 of 2)-files"
mkdir -p "$J/sys" "$J/results"
cp -r "$O/." "$J/sys/"
printf 'stack 20000\ncd SYS:\nPage3D\n' > "$J/sys/s/Startup-Sequence"
cp $H/start.sh $H/stop.sh $H/drive.py $H/amiga.fs-uae "$J/"
