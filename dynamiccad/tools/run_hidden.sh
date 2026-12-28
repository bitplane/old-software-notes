#!/bin/bash
# Run from a private copy of the working directory. See ../how-to.md.
set -euo pipefail
if (( $# != 2 )) || [[ ! $2 =~ ^69[0-9]$ ]]; then
  echo "Usage: run_hidden.sh WORK_DIRECTORY DISPLAY_NUMBER (690–699)" >&2
  exit 2
fi
scripts=$(dirname "$(realpath "$0")")
cd "$1"
display_number=$2

# Use only the session's isolated X server.
source bin/hidden-display.sh
export DISPLAY=":$display_number"
export HOME="$PWD/home" TMPDIR="$PWD/home"
export XDG_CONFIG_HOME="$HOME/config" XDG_DATA_HOME="$HOME/data" XDG_CACHE_HOME="$HOME/cache"
export __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/50_mesa.json
export LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=1
unset XAUTHORITY
if [[ -e /tmp/.X${display_number}-lock || -e /tmp/.X11-unix/X${display_number} ]] ||
   timeout 2 xdpyinfo >/dev/null 2>&1; then
  echo "Display $DISPLAY is already in use." >&2
  exit 1
fi

mkdir -p base out home
nice -n 10 Xvfb "$DISPLAY" -screen 0 1024x768x24 -nolisten tcp > xvfb.log 2>&1 &
xpid=$!
cleanup() {
  if [[ -n ${emulator_pid:-} ]]; then
    kill "$emulator_pid" 2>/dev/null || true
    wait "$emulator_pid" 2>/dev/null || true
  fi
  kill "$xpid" 2>/dev/null || true
  wait "$xpid" 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
hidden_ready "$display_number" && kill -0 "$xpid"
nice -n 10 python3 -I "$scripts/isolate.py" "$PWD/bin/fs-uae" \
  --base-dir="$PWD/base" --amiga-model=A1200 --kickstart-file="$PWD/media/kick31.rom" \
  --fast-memory=8192 --floppy-drive-count=3 --floppy-drive-speed=800 --warp-mode=1 \
  --floppy-drive-0="$PWD/media/disk1.adf" --floppy-drive-1="$PWD/media/drive1.adf" \
  --floppy-drive-2="$PWD/media/disk2.adf" --floppy-drive-0-sounds=off \
  --hard-drive-0="$PWD/out" --hard-drive-0-label=Drawings \
  --fullscreen=0 --window-width=960 --window-height=720 --volume=0 \
  --automatic-input-grab=1 > emu.log 2>&1 &
emulator_pid=$!
wait "$emulator_pid"
