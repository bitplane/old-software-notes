#!/usr/bin/env bash
# Run this script with tools/box, inside the workshop container.
set -euo pipefail
script_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
program_dir=$(cd "$script_dir/../../.." && pwd)
shop=$(cd "$program_dir/../.." && pwd)
work=~/work/3d-graphics-drawing-board-c64
display=${DISPLAY_NUMBER:-1550}
case "$display" in 155[0-9]) ;; *) echo "Use display 1550 through 1559" >&2; exit 1;; esac
mkdir -p "$work"/{roms,replay,disk-source}
if [[ $1 == prepare ]]; then
    rom_source=$2
    for name in kernal-901227-03.bin basic-901226-01.bin chargen-901225-01.bin dos1541-325302-01+901229-05.bin; do
        cp "$rom_source/$name" "$work/roms/$name"
    done
    unar -f -D -o "$work/disk-source" "$program_dir/original/3dgdb_c64.rar"
    find "$work/disk-source" -iname '*.d64' -exec cp '{}' "$work/master.d64" \;
    test -s "$work/master.d64"
    exit
fi
cp "$script_dir/drive.py" "$work/replay/drive.py"
cp "$2" "$work/replay/actions.txt"
cd "$work"
if [[ $1 == fresh || $1 == record ]]; then
    cp master.d64 session.d64
fi
if [[ -S /tmp/.X11-unix/X$display ]]; then
    echo "Display :$display is already in use" >&2
    exit 1
fi
case "$1" in
    output) : > well-mps801.bin; : > well-1520.bin ;;
    mps802) : > well-mps802.bin ;;
esac
Xvfb ":$display" -screen 0 1024x768x24 -nolisten tcp > "xvfb-$display.log" 2>&1 &
xvfb_pid=$!
trap 'kill "$xvfb_pid" 2>/dev/null || true; wait "$xvfb_pid" 2>/dev/null || true' EXIT
for try in {1..50}; do
    [[ -S /tmp/.X11-unix/X$display ]] && break
    sleep .1
done
"$shop/tools/sandbox" --display "$display" "$work" -- python3 -u "$work/replay/drive.py" "$1"
