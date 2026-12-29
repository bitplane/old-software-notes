#!/bin/bash
# tools/box bash .../tools/setup.sh   (after installer prerequisites, see try.md)
# Puts Terramodel together from the InstallShield cabinets, because the installer itself ends with error 0x8000FFFF.
# Expects: $W/x/app (innoextract -d $W/x of Geocomp's installer) and a Wine prefix in $W/wineprefix.
set -e
W=$HOME/work/terramodel
mkdir -p $W/un; unshield -d $W/un x $W/x/app/data1.cab >$W/unshield.log
B=$W/wineprefix/drive_c/tm2; mkdir -p $B/program $B/shared $W/wineprefix/drive_c/d
cd $W/un
for d in TMProgramFilesUS CoreSysMan CoreSysManNTSelfReg SnowBoundDll Sxlrt233; do cp -r $d/. $B/program/; done
cp -r SharedProgramFilesUS/. $B/shared/
for d in Formats Fonts ImportExport Tmls Blocks ACADFonts; do
  mkdir -p $B/shared/$d $B/program/$d; cp -r $d/. $B/shared/$d/; cp -r $d/. $B/program/$d/; done
# unshield writes "English_(US)"; the program wants the space, or it starts with no menu bar
find $B -type d -name 'English_(US)' | while read d; do mv "$d" "$(dirname "$d")/English (US)"; done
# Needed for DWG/DXF and other exports: the modules look for ..\Terramodel\ beside Shared (tmwctl.dll)
ln -sfn program $B/Terramodel
