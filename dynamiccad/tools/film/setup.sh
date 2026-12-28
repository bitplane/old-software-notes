#!/usr/bin/env bash
# Run the reference DynamicCAD layout in a private recording folder.
set -euo pipefail

if (( $# != 3 )) || [[ ! $2 =~ ^123[0-9]$ ]]; then
    echo "Usage: setup.sh PRIVATE_WORK_DIRECTORY ASSIGNED_DISPLAY_NUMBER WORKSHOP_ROOT" >&2
    exit 2
fi

repo=$(realpath "$3")
program="$repo/programs/dynamiccad"
mkdir -p "$1"
cd "$1"
if [[ -e bin || -e media || -e out ]]; then
    echo "Use a fresh private work directory for this setup." >&2
    exit 1
fi
mkdir -p bin media out tools
cp "$repo/shared/amiga/root/usr/bin/"{fs-uae,xte} bin/
cp "$repo/shared/amiga/root/usr/share/fs-uae/fs-uae.dat" bin/
cp "$repo/shared/tools/hidden-display.sh" bin/
cp "$repo/shared/amiga/KICK31.ROM" media/kick31.rom
for disk in 1 2; do
    stem="DynamicCAD Rev 2.1 (1986)(Drafting Dynamics)(Disk $disk of 2)"
    cp "$program/original/x/$stem/$stem.adf" "media/disk$disk.adf"
done
cp media/disk2.adf media/drive1.adf
# File In and Out need a populated directory. These seed pairs are workshop drawings.
cp "$program/new/testdata/"{bracket,dims,line}.{drw,dbm} out/
cp "$program/new/notes/tools/isolate.py" tools/
sed -e 's/\^69\[0-9\]\$/^[1-9][0-9]{2,4}$/' \
    -e 's/(690–699)/(assigned private display)/' -e 's/--warp-mode=1/--warp-mode=0/' \
    "$program/new/notes/tools/run_hidden.sh" > tools/run_hidden.sh
exec bash tools/run_hidden.sh "$PWD" "$2"
