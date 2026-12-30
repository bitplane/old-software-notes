#!/bin/bash
# reset.sh: stop DOSBox-X (by its own pid), forget the recent drawings, start again and open CAD4 on an empty sheet.
export W=$(dirname "$(dirname "$(readlink -f "$0")")")
P=$(awk '$1=="dosbox"{p=$2}END{print p}' $W/pids); if [ -n "$P" ]; then kill $P; sleep 5; fi
[ "$1" != keep ] && [ -f $W/C/CAD4BHV/BELLCRNK.TCD ] && mv $W/C/CAD4BHV/BELLCRNK.TCD $W/old/rehearsal-$$.TCD
python3 -I - <<'PY'
import os, pathlib, re
ini = pathlib.Path(os.environ['W'] + '/C/WINDOWS/CAD4BHV.INI')
t = ini.read_bytes().decode('latin1')
for sec, body in (('File List', ''), ('Library List', ''), ('Drawing', 'Count=0\r\n')):
    t = re.sub(r'(\[' + sec + r'\]\r?\n)(?:(?!\[).*\r?\n?)*', lambda m: m.group(1) + body + '\r\n', t)
ini.write_bytes(t.encode('latin1'))
PY
W=$W D=315 bash $W/tools/start.sh
sleep 30
W=$W D=315 bash $W/tools/d.sh c 400 450 w 2 k Return w 20 s reset
