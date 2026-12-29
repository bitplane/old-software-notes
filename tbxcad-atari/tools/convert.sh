#!/bin/bash
# tools/box env TBX_DISPLAY=N bash convert.sh NAME...   turns C:\TBX\NAME.DXF into NAME.TBX with the supplied TBX_DXF.PRG,
# one converter run per file: within one run the converter keeps its counts and writes empty entries into the next file.
# The .DXF files must already lie in $HOME/work/tbxcad-atari/c/TBX, and no NAME.TBX of the same name.
T=$(dirname "$(readlink -f "$0")")
F=$HOME/work/tbxcad-atari/c/TBX
for n in "$@"; do
  # on a busy machine keys get lost while the selector draws, so wait long and try up to three times
  for try in 1 2 3; do
    bash $T/stop.sh >/dev/null; bash $T/start.sh dxf
    bash $T/d.sh home w:4 c:217,181 w:6 k:Escape w:3 t:$n.DXF w:3 s:a_$n k:Return w:6 s:c_$n k:space w:5 k:Return w:4
    [ -f $F/$n.TBX ] && break
  done
  ls $F/$n.TBX
done
bash $T/stop.sh
