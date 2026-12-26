#!/bin/bash
set -euo pipefail
work=$(cd "$(dirname "$0")/.." && pwd -P)
cd "$work"
source tools/hidden-display.sh
: "${DISPLAY:?}" "${XAUTHORITY:?}"
export XDG_CONFIG_HOME="$work/host/config" XDG_CACHE_HOME="$work/host/cache"
export XDG_DATA_HOME="$work/host/data" LIBGL_ALWAYS_SOFTWARE=1
unset XDG_RUNTIME_DIR
export __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/50_mesa.json
export LP_NUM_THREADS=2 GALLIUM_DRIVER=llvmpipe
ulimit -c 0
hidden_ready "${DISPLAY#:}"
config="$work/run/draw-plus.fs-uae"
cat tools/draw-plus.fs-uae > "$config"
printf '%s\n' \
    "kickstart_file = $work/disk/kick.rom" \
    "floppy_drive_0 = $work/disk/draw-plus.adf" \
    "hard_drive_0 = $work/guest" \
    "base_dir = $work/host" >> "$config"
exec nice -n 10 tools/isolate "$work" "$work/tools/usr/bin/fs-uae" "$config"
