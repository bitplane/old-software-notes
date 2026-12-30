#!/usr/bin/env bash
# Run inside tools/box. The job has its own guest disk and hidden display.
set -euo pipefail
shop=$(cd "$(dirname "$0")/../../../../.." && pwd)
work=${FP_WORK:-~/work/floorplan-plus}
display=${FP_DISPLAY:-1510}
case $display in 151[0-9]) ;; *) exit 2;; esac
export DISPLAY=:$display
source "$shop/shared/tools/hidden-display.sh"

case ${1:-start} in
    start|install)
        if xdpyinfo >/dev/null 2>&1; then
            echo "Display $DISPLAY is already in use" >&2
            exit 1
        fi
        mkdir -p "$work"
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
                : > "$work/$part.pid"
            fi
        done
        exit
        ;;
    *) exit 2 ;;
esac

run='win C:\FP2\FP2WIN.EXE'
[[ ${1:-start} != install ]] || run='win D:\SETUP.EXE'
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
cycles=fixed 60000
[mixer]
nosound=true
[autoexec]
mount c $work/c
mount d $work/cdd
c:
set PATH=C:\WINDOWS;%PATH%
$run
CONF
setsid "$shop/tools/sandbox" --display "$display" "$work" -- \
    dosbox-x -conf "$work/dosbox.conf" -nomenu \
    </dev/null >"$work/guest.log" 2>&1 &
echo "$!" >"$work/guest.pid"
