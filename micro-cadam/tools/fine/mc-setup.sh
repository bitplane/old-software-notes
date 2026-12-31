#!/bin/bash
# setup.sh: make the two disks for QEMU: A: a FreeDOS 1.4 start diskette, C: a 32 MB FAT16 disk with the demo as supplied.
# Run once in tools/box. Needs W (work folder) with dl/FD14-FloppyEdition.zip from freedos.org.
set -e
W=${MCW:-~/work/micro-cadam}; SHOP=${SHOP:?}; export MTOOLS_SKIP_CHECK=1
mkdir -p $W/unpack $W/join $W/un $W/hd $W/shots $W/fd
(cd $W/fd; 7z x -y ../dl/FD14-FloppyEdition.zip 144m/x86BOOT.img >/dev/null)
(cd $W/unpack; 7z x -y $SHOP/programs/micro-cadam/original/gepackt.exe >/dev/null)
n=1; for f in DISK1 DISK2 DISK3; do cp $W/unpack/$f/MCD.ZIP $W/join/mcd.z0$n; n=$((n+1)); done; cp $W/unpack/DISK4/MCD.ZIP $W/join/mcd.zip
which zip >/dev/null || sudo apt-get install -y zip >/dev/null 2>&1
(cd $W/join; zip -q -s 0 mcd.zip --out full.zip); (cd $W/un; unzip -q -o $W/join/full.zip)
A=$W/hd/a.img; cp $W/fd/144m/x86BOOT.img $A; mdir -b -i $A ::/
