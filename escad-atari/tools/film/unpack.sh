#!/bin/bash
# unpack.sh - run in tools/box: makes the clean C: drive from the original floppy image
W=$(cd "$(dirname "$0")/.." && pwd); D=~/oldcad-data
mkdir -p $W/unpack/disk $W/c; cd $W/unpack
cp "$D/programs/escad-atari/original/Floppyshop Art 4427 (19xx)(Floppyshop).st" esc-bpb.st
printf '\001\000' | dd of=esc-bpb.st bs=1 seek=14 conv=notrunc status=none
printf '\371' | dd of=esc-bpb.st bs=1 seek=21 conv=notrunc status=none
MTOOLS_SKIP_CHECK=1 mcopy -s -n -m -i esc-bpb.st '::ESCAD' disk/ && cp -a disk/ESCAD $W/c/
