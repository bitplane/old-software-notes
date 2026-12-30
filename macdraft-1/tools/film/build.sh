#!/bin/bash
# Inside the box: a fresh boot disk holding only the program in a folder "MacDraft".
set -e
W=${WORK:?set WORK to the work folder}
cp $W/dl/System753.dsk $W/emu/boot.dsk
hmount $W/emu/boot.dsk >/dev/null
python3 -I $W/tools/tohfs.py $W/bin_md ':MacDraft'
hls -l ':MacDraft'
humount
printf '%s\n' "disk $W/emu/boot.dsk" "rom $W/dl/Quadra-650.rom" "screen win/640/480" "ramsize 8388608" "modelid 14" \
 "displaycolordepth 8" "cpu 4" "fpu true" "nosound true" "nocdrom true" "nogui true" "jit false" "ignoresegv true" > $W/emu/prefs
