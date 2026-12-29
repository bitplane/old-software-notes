#!/bin/bash
# First time only:  tools/box bash $W/scripts5/setup.sh   (scripts copied there). Makes the Windows 3.1
# disk folder, installs the program and leaves it stopped. Its steps were run by hand, not as a whole.
set -e
. "$(dirname "$0")/env.sh"; S=$(dirname "$0")
mkdir -p $W/c $W/a $W/shots $W/unpack
cp -r $HOME/work/quilt-pro/hd_fresh_C/WINDOWS $W/c/     # any installed Windows 3.1 folder with MouseSpeed=0 in WIN.INI
python3 -I -m zipfile -e $shop/programs/home-design-3d/original/homedesign3d/3dhome.zip $W/unpack
cp $W/unpack/SETUP.EXE $W/unpack/DISK1.RCF $W/a/
bash $S/start.sh; sleep 2
bash $S/drive.sh click 107 91 click 122 225 type 'A:\SETUP.EXE' key Return sleep 8 click 392 252 sleep 15 click 399 340
bash $S/stop.sh all
