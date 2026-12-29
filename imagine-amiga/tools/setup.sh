#!/bin/bash
# setup.sh JOBDIR : build the Amiga hard-disk folder for Imagine 4.0 in JOBDIR/amiga. Run inside the box, from the workshop:
#   tools/box timeout 200 bash programs/imagine-amiga/new/try/setup.sh ~/work/imagine-amiga
# Then, also from the workshop (N = your display number):
#   tools/box timeout 60 bash ~/work/imagine-amiga/amiga/start.sh N --uae_fpu_model=68882 --ntsc_mode=1
#   tools/box timeout 90 python3 ~/work/imagine-amiga/amiga/drive.py N sleep:3 500,300,1 sleep:3 amiga:2 sleep:5 shot:detail
#   tools/box timeout 30 bash ~/work/imagine-amiga/amiga/stop.sh
set -eu
J=${1:?job folder}; S=$PWD; A=$J/amiga; U=$J/unpack; T=$(cd "$(dirname "$0")" && pwd)
[ -d "$S/programs/imagine-amiga/original" ] || { echo "run this from the workshop folder" >&2; exit 2; }
N="Imagine v4.0 (1995)(Impulse)(NTSC)(Disk"
mkdir -p "$A/sys/Imagine" "$A/sys/Libs" "$A/sys/s" "$A/results" "$A/shots"
for i in 1 2 3; do
  mkdir -p "$U/a$i"; f="$S/programs/imagine-amiga/original/x/$N $i of 3)[HD]/$N $i of 3)[HD]-files/im40_$i.LZH"
  (cd "$U/a$i" && lha xfq "$f")
done
cp "$U"/a1/* "$U"/a2/Imagine.pal "$A/sys/Imagine/"
cp -r "$U"/a3/{attribs,docs,effects,objects,textures} "$A/sys/Imagine/"
cp "$S"/shared/amiga/w1/emu/lite/Libs/* "$A/sys/Libs/"
chmod -R u+rw "$A/sys"
printf 'stack 40000\ncd SYS:Imagine\nImagine.fp\n' > "$A/sys/s/startup-sequence"
cp "$T"/{start.sh,stop.sh,drive.py,amiga.fs-uae} "$A/"
