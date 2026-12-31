#!/bin/bash
# one-time setup: own copy of Windows 3.1, both floppies' files in C:\INST, config and scripts
set -e
W=${OC_WORK:-~/work/3d-home-architect-11}
P=${OC_PROG:?set OC_PROG to the programs/3d-home-architect-11 folder}
mkdir -p $W/scripts $W/shots $W/hd/C/INST $W/home $W/unpack
cp -r ${OC_WIN31:?set OC_WIN31 to the C: folder of a clean Windows 3.1}/. $W/hd/C/
cd $W/unpack
7z x -y "$P/original/3D Home Architect 1.1 (1994) (3.5-1.44mb).7z" >/dev/null
cd "3D Home Architect 1.1 (1994) (3.5-1.44mb)"
for i in DISK01.IMG DISK02.IMG; do 7z x -y -aoa -o$W/hd/C/INST $i >/dev/null; done
cp $P/new/notes/tools/{x.sh,start.sh,stop.sh,g.py} $W/scripts/
sed "s#@W@#$W#g" $P/new/notes/tools/work.conf.in > $W/work.conf
chmod +x $W/scripts/*
