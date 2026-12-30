#!/usr/bin/env bash
# Run inside tools/box.
set -euo pipefail
shop=$(cd "$(dirname "$0")/../../../../.." && pwd)
work=${HD3_WORK:-~/work/home-design-3d}
display=${HD3_DISPLAY:-1520}
[[ $display == 152[0-9] ]]
export DISPLAY=:$display
source "$shop/shared/tools/hidden-display.sh"

case ${1:-start} in
    prepare)
        windows=${2:?Pass the installed Windows directory}
        mkdir -p "$work/c" "$work/a" "$work/shots"
        cp -r -- "$windows" "$work/c/WINDOWS"
        python3 - "$work/c/WINDOWS/WIN.INI" <<'PY'
from pathlib import Path
import re
import sys
path = Path(sys.argv[1])
data = path.read_bytes()
data = re.sub(rb"(?im)^MouseSpeed=.*(?:\r?\n|$)", b"", data)
mouse = re.search(rb"(?im)^\[mouse\]\r?\n", data)
if mouse:
    data = data[:mouse.end()] + b"MouseSpeed=0\r\n" + data[mouse.end():]
else:
    data += b"\r\n[Mouse]\r\nMouseSpeed=0\r\n"
path.write_bytes(data)
PY
        cp "$shop/programs/home-design-3d/original/homedesign3d/x/"{SETUP.EXE,DISK1.RCF} "$work/a/"
        exit
        ;;
    start|install)
        if xdpyinfo >/dev/null 2>&1; then
            echo "Display $DISPLAY is already in use" >&2
            exit 1
        fi
        setsid Xvfb "$DISPLAY" -screen 0 1024x768x24 -nolisten tcp \
            </dev/null >"$work/xvfb.log" 2>&1 &
        echo "$!" >"$work/xvfb.pid"
        hidden_ready "$display"
        ;;
    restart)
        kill "$(cat "$work/guest.pid")"
        sleep 2
        hidden_ready "$display"
        ;;
    stop)
        for part in guest xvfb; do
            if [[ -s "$work/$part.pid" ]]; then
                kill "$(cat "$work/$part.pid")" 2>/dev/null || true
                : >"$work/$part.pid"
            fi
        done
        exit
        ;;
    *) exit 2 ;;
esac

run='win C:\HDW3D-EV\HDW3D.EXE'
[[ ${1:-start} != install ]] || run='win A:\SETUP.EXE'
cat >"$work/dosbox.conf" <<CONF
[sdl]
autolock=true
mouse_emulation=always
sensitivity=100
output=surface
[dosbox]
machine=svga_s3
memsize=32
quit warning=false
[cpu]
core=normal
cputype=486
cycles=fixed 160000
[mixer]
nosound=true
[autoexec]
mount c $work/c
mount a $work/a -t floppy
c:
set PATH=C:\\WINDOWS;%PATH%
$run
CONF
setsid "$shop/tools/sandbox" --display "$display" "$work" -- \
    dosbox-x -fastlaunch -nomenu -conf "$work/dosbox.conf" \
    </dev/null >"$work/guest.log" 2>&1 &
echo "$!" >"$work/guest.pid"
