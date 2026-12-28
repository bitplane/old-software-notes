#!/usr/bin/env bash
set -euo pipefail
scripts=$(cd -- "$(dirname -- "$0")" && pwd)
draw=${1:?Pass the verification guest DRAW directory}
pictures=${2:?Pass the reopened screenshot directory}
[[ -s $draw/SCRAPER.CAD && -s $draw/SCRAPER.SLB ]]
[[ ! -e $draw/SCRAPER.DXF && ! -e $draw/SCRAPER.POR ]]
python3 "$scripts/capture.py" "$scripts/export.cues" --snapshots "$pictures"
[[ -s $draw/SCRAPER.DXF ]]
python3 - "$draw/SCRAPER.POR" <<'PY'
from pathlib import Path
import sys

file = Path(sys.argv[1])
tag, path, payload = file.read_bytes().split(b"\r\n", 2)
if tag != b"header" or path.rsplit(b"\\", 1)[-1].upper() != b"SCRAPER.POR":
    raise SystemExit(f"Unexpected Drafix POR header in {file}")
file.write_bytes(b"\r\n".join((tag, b"SCRAPER.POR", payload)))
PY
python3 "$scripts/capture.py" "$scripts/reopen.cues" --snapshots "$pictures"
