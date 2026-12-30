#!/usr/bin/env bash
# Run inside tools/box. Reuse the same private drive files between sessions.
set -euo pipefail
cd "${FLEX_WORK:-~/work/flexidraw-c64}"
display=${FLEX_DISPLAY:-1570}
shop=~/oldcad-data
if [[ ! -S /tmp/.X11-unix/X$display ]]; then
    setsid Xvfb ":$display" -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 </dev/null &
    echo $! >xvfb.pid
    for attempt in {1..30}; do
        [[ -S /tmp/.X11-unix/X$display ]] && break
        sleep .1
    done
    setsid env DISPLAY=":$display" openbox >openbox.log 2>&1 </dev/null &
    echo $! >openbox.pid
    sleep .5
fi
if [[ -e vice.pid ]] && kill -0 "$(cat vice.pid)" 2>/dev/null; then
    echo 'VICE is already running in this work folder' >&2
    exit 1
fi
work=$PWD
setsid "$shop/tools/sandbox" --display "$display" "$work" -- x64sc     -config "$work/vicerc" -kernal "$work/roms/kernal-901227-03.bin"     -basic "$work/roms/basic-901226-01.bin" -chargen "$work/roms/chargen-901225-01.bin"     -dos1541 "$work/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive     +sound +confirmonexit -VICIIfilter 0 -controlport1device 16 \
    -device4 1 -iecdevice4 -pr4drv raw -pr4output text -pr4txtdev 0 -prtxtdev1 "$work/print.raw" \
    -warp -autostart "$work/disks/s1.g64" >vice.log 2>&1 </dev/null &
echo $! >vice.pid
