#!/bin/bash
# builddisk.sh: copy of the System disk with the VersaCAD folder in :VersaCAD: (data + resource forks, type/creator)
set -e
cd ~/work/versacad-mac
python3 -I scripts/ad2bin.py unpack2 bin > emu/forks.txt
cp dl/System753.dsk emu/boot.dsk
hmount emu/boot.dsk >/dev/null
python3 -I scripts/tohfs.py 'bin/VersaCAD 2.1 f' ':VersaCAD'
hls -l ':VersaCAD'
humount
