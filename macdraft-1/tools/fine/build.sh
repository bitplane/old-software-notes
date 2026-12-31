#!/bin/bash
# once, inside the box: unpack the emulator and the program, make the boot disk
set -e
W=~/work/macdraft-1; export HOME=$W; cd $W; mkdir -p x xfer emu/cache unpack
[ -d emu/b2 ] || { cd x; /data/work/data-macdraft-1/dl/BasiliskII-x86_64.AppImage --appimage-extract >/dev/null 2>&1; mv squashfs-root ../emu/b2; cd ..; }
unar -q -forks hidden -o unpack $1
find unpack | head -20
python3 -I scripts/ad2bin.py unpack bin
cp dl/System753.dsk emu/boot.dsk
hmount emu/boot.dsk >/dev/null
python3 -I scripts/tohfs.py bin ':MacDraft'
hls -lR ':MacDraft'
humount
printf '%s\n' "disk $W/emu/boot.dsk" "extfs $W/xfer" "rom $W/dl/Quadra-650.rom" "screen win/640/480" "ramsize 16777216" "modelid 14" "displaycolordepth 8" "cpu 4" "fpu true" "nosound true" "nocdrom true" "nogui true" "jit false" "ignoresegv true" > emu/prefs
