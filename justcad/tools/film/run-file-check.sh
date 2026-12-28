#!/usr/bin/env bash
set -euo pipefail
if [[ $# != 6 ]]; then
    echo "Usage: $0 REPO GUEST_DIR DISPLAY_NUMBER LIVE_ISO RAW_DISK INSTALL_ISO" >&2
    exit 2
fi
repo=$(realpath -e "$1")
guest_dir=$(realpath -m "$2")
display_number=$3
live_iso=$(realpath -e "$4")
raw_disk=$(realpath -e "$5")
install_iso=$(realpath -e "$6")
. "$repo/shared/tools/hidden-display.sh"

if [[ ! $display_number =~ ^[0-9]{3,5}$ ]] ||
   [[ -e /tmp/.X11-unix/X$display_number || -e /tmp/.X$display_number-lock ]]; then
    echo "Choose a free hidden display assigned to this session." >&2
    exit 2
fi
mkdir -- "$guest_dir"
cd -- "$guest_dir"
cp --reflink=auto --sparse=always "$raw_disk" drawings.raw

export DISPLAY=":$display_number"
Xvfb "$DISPLAY" -screen 0 800x600x24 -nolisten tcp -extension GLX > xvfb.log 2>&1 &
xvfb_pid=$!
cleanup() {
    kill "$xvfb_pid" 2>/dev/null || true
    wait "$xvfb_pid" 2>/dev/null || true
}
trap cleanup EXIT
hidden_ready "$display_number"

qemu-system-i386 -machine pc,accel=tcg -m 512 -vga std -display sdl \
    -boot order=d -nic none -rtc base=2026-12-27T10:00:00 \
    -drive file=drawings.raw,format=raw,if=ide,index=0 \
    -drive "file=$live_iso,media=cdrom,if=ide,index=2,readonly=on" \
    -drive "file=$install_iso,media=cdrom,if=ide,index=3,readonly=on" \
    -usb -device usb-tablet -qmp unix:qmp.sock,server=on,wait=off
