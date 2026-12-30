#!/bin/bash
# builddisk.sh: copy of the System disk with the VersaCAD folder in :VersaCAD: (data + resource forks, type/creator)
set -e
cd ~/work/versacad-mac
python3 -I scripts/ad2bin.py unpack2 bin > emu/forks.txt
cp dl/System753.dsk emu/boot.dsk
hmount emu/boot.dsk >/dev/null
python3 -I scripts/tohfs.py 'bin/VersaCAD 2.1 f' ':VersaCAD'
# line types, fonts and patterns beside the programs (where they are looked for first)
for f in "bin/VersaCAD 2.1 f/Utilities/"*.bin; do n=$(basename "$f" .bin); hcopy -m "$f" ":VersaCAD:$n"; done
# the program asks for its line types as VCADstyles; the archive has them as VCADpatterns
hcopy -m "bin/VersaCAD 2.1 f/Utilities/VCADpatterns.bin" ":VersaCAD:VCADstyles"
hrename ":VersaCAD:startup" ":VersaCAD:startup.off"   # as in the run that worked; effect of this file not tested
humount
