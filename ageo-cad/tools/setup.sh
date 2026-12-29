#!/bin/bash
# setup.sh : build the private boot volume. Run from the workshop folder (no emulator needed):
#   bash programs/ageo-cad/new/notes/tools/setup.sh
S=$PWD; J=$HOME/work/ageo-cad; A=$J/amiga; T=$S/programs/ageo-cad/new/notes/tools
[ -e "$A/sys" ] && { echo "$A/sys exists already" >&2; exit 1; }
mkdir -p "$A/sys/AGeo" "$A/results"
cp "$T"/{start.sh,stop.sh,drive.py,amiga.fs-uae,load.sh,save.sh,add.sh,menu.sh} "$A/"
for d in C Classes Devs Fonts L Libs Locale Prefs S System; do cp -r "$S/programs/maxoncad/setup/sys/$d" "$A/sys/"; done
chmod -R u+w "$A/sys"
cp "$T/Startup-Sequence" "$A/sys/S/Startup-Sequence"
cp -r "$S/programs/ageo-cad/original/x/Ageocadv0.78b/." "$A/sys/AGeo/"; chmod -R u+rw "$A/sys/AGeo"
# Stand-ins for the MagicWB fonts: helvetica under the name XHelvetica, courier under XEN
python3 -I - "$A/sys/Fonts" <<'P'
import sys, shutil
F = sys.argv[1]
for new, old in (("XHelvetica", "helvetica"), ("XEN", "courier")):
    d = bytearray(open(f"{F}/{old}.font", "rb").read())
    for i in range(int.from_bytes(d[2:4], "big")):
        o = 4 + 260 * i
        name = bytes(d[o:o+256]).split(b"\0")[0].decode()
        d[o:o+256] = (new + "/" + name.split("/")[1]).encode().ljust(256, b"\0")
    open(f"{F}/{new}.font", "wb").write(d)
    shutil.copytree(f"{F}/{old}", f"{F}/{new}")
P
