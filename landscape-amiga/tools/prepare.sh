#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
workshop=~/oldcad-data
workbench="$workshop/shared/amiga/emu-master/lite"
archive="$workshop/programs/landscape-amiga/original/x/LandScape"
if [[ -e system ]]; then
    echo 'The job already has a System volume.' >&2
    exit 1
fi
mkdir -p system/{C,Devs,LandScape,Libs,S} output
cp "$workbench/C/SetPatch" system/C/
cp "$workbench/Devs/system-configuration" system/Devs/
cp "$workbench/Libs/mathtrans.library" "$archive/arp.library" system/Libs/
cp "$archive"/{LandScape,LandScape.info,LandScape.docs,LandScape.docs.info,LandScape.release_notes,LandScape.release_notes.info} system/LandScape/
cat > system/S/Startup-Sequence <<'BOOT'
C:SetPatch QUIET
CD SYS:LandScape
SYS:LandScape/LandScape
BOOT
