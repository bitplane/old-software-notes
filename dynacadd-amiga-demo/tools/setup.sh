# setup.sh WORKSHOP : build the Amiga boot drive for the demo in $HOME/tmp/oc-learn-dynacadd-amiga/amiga, inside the box.
#   tools/box timeout 120 bash .../new/notes/tools/setup.sh /path/to/workshop
W=${1:?workshop folder}; J=$HOME/tmp/oc-learn-dynacadd-amiga; T=$(cd "$(dirname "$0")" && pwd)
O=$W/programs/dynacadd-amiga-demo/original; B=$W/programs/maxoncad/setup/sys; S=$J/amiga/sys
mkdir -p "$J/x" "$J/amiga/results" "$S/DynaCADD/Figures" "$S/DynaCADD/Transfer" "$S/Prefs/Env-Archive/Sys"
for n in 1 2 3 4; do mkdir -p "$J/x/d$n"; (cd "$J/x/d$n" && lha xq "$O/DynaCADD_$n.lha"); done
for d in C Devs Fonts L Libs S; do mkdir -p "$S/$d"; cp -r "$B/$d/." "$S/$d/"; done
chmod -R u+w "$S"
for n in 1 2 4; do cp -r "$J/x/d$n/DynaCADD/." "$S/DynaCADD/"; done   # disk 3 holds the FPU build of the program
cp "$B/Prefs/Env-Archive/Sys/screenmode.prefs" "$S/Prefs/Env-Archive/Sys/"   # PAL hires laced 640x512
chmod -R u+w "$S"
cp "$T/startup-sequence.txt" "$S/S/Startup-Sequence"
cp "$T/start.sh" "$T/stop.sh" "$T/drive.py" "$T/amiga.fs-uae" "$J/amiga/"
