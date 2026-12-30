#!/usr/bin/env bash
# Run inside tools/box after installing this job's capture build as WORK/kit.
set -euo pipefail
work=$(realpath "$1")
take=$work/$2
shop=~/oldcad-data
display=${3#:}
case "$display" in 151[0-9]) ;; *) exit 2;; esac
mkdir -p "$take/f" "$take/snap"
sed "s|__SHARE_PATH__|$work/kit|g" "$work/kit/cap32.cfg.tmpl" > "$take/cap32.cfg"
if [[ -e /tmp/.X11-unix/X$display ]]; then
    echo "Display :$display is in use" >&2
    exit 1
fi
Xvfb ":$display" -screen 0 1024x768x24 -nolisten tcp > "$take/xvfb.log" 2>&1 &
xpid=$!
trap 'kill "$xpid" 2>/dev/null || true; wait "$xpid" 2>/dev/null || true' EXIT
for _ in {1..30}; do
    [[ -S /tmp/.X11-unix/X$display ]] && break
    sleep .1
done
"$shop/tools/sandbox" --display "$display" "$work" -- env FILM="$take" timeout 360 "$work/kit/cap32" \
    -c "$take/cap32.cfg" -O system.model=2 -O system.limit_speed=0 -O video.scr_fps=0 -O video.scr_led=0 \
    -O sound.enabled=0 -O video.scr_scale=2 -O video.scr_style=0 "$take/program.dsk" "$take/data.dsk" > "$take/cap32.log" 2>&1
