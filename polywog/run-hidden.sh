#!/usr/bin/env bash
# Boot PolyWog from a private Amiga system volume on a hidden display.
set -euo pipefail
ulimit -c 0

if [[ $# -lt 2 || $# -gt 3 || ! $2 =~ ^[1-9][0-9]{2,4}$ ]]; then
    echo "Usage: run-hidden.sh WORKDIR DISPLAY_NUMBER [REQTOOLS_ARCHIVE]" >&2
    exit 2
fi

notes=$(dirname "$(realpath "$0")")
repo=$(cd "$notes/../../../.." && pwd -P)
display_number=$2
reqtools_archive=${3:-}
if [[ -n $reqtools_archive ]]; then
    reqtools_archive=$(realpath -e "$reqtools_archive")
fi
mkdir -p "$1"
cd "$1"
work=$(pwd -P)
reqtools_archive=${reqtools_archive:-"$work/ReqToolsLib.lha"}

if [[ ! -e system ]]; then
    if [[ ! -f $reqtools_archive ]]; then
        printf 'Supply ReqToolsLib.lha from https://aminet.net/package/util/libs/ReqToolsLib\n' >&2
        exit 1
    fi

    staging=$(mktemp -d "$work/system-setup.XXXXXX")
    mkdir "$staging/Polywog"
    source_system="$repo/shared/screening/cad-screen/amiga/sys"
    for directory in C Classes Devs Fonts L Libs Locale Prefs Rexxc S System; do
        cp -a "$source_system/$directory" "$staging/"
    done
    cp -a "$repo/programs/polywog/original/x/polywog194/." "$staging/Polywog/"
    lha pq "$reqtools_archive" ReqToolsLib/reqtools.library > "$staging/Libs/reqtools.library"
    test -s "$staging/Libs/reqtools.library"
    # Amiga IFF ScreenMode preferences for PAL High Res Laced, 640×512, 8 colours.
    python3 - "$staging/Prefs/Env-Archive/Sys/screenmode.prefs" <<'PY'
import sys
from pathlib import Path

prefs = bytes.fromhex(
    "464f524d00000036505245465052484400000006000000000000"
    "5343524d0000001c00000000000000000000000000000000000290040280020000030001"
)
Path(sys.argv[1]).write_bytes(prefs)
PY
    cat > "$staging/S/Startup-Sequence" <<'AMIGA'
C:SetPatch QUIET
FailAt 21
C:MakeDir RAM:T RAM:Clipboards RAM:ENV RAM:ENV/Sys
C:Copy >NIL: ENVARC: RAM:ENV ALL NOREQ
C:Assign ENV: RAM:ENV
C:Assign T: RAM:T
C:Assign CLIPS: RAM:Clipboards
C:Assign LIBS: SYS:Classes ADD
C:Assign FONTS: SYS:Fonts
C:IPrefs
Path RAM: C: SYS:Rexxc SYS:System S:
C:LoadWB
Stack 30000
CD SYS:Polywog
Polywog
AMIGA
    mv -T "$staging" system
fi

source "$repo/shared/tools/hidden-display.sh"
export DISPLAY=:$display_number LP_NUM_THREADS=1 LIBGL_ALWAYS_SOFTWARE=1
export __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/50_mesa.json
export __GLX_VENDOR_LIBRARY_NAME=mesa
export XDG_CONFIG_HOME="$work/home/config" XDG_DATA_HOME="$work/home/data"
export XDG_CACHE_HOME="$work/home/cache"
unset XAUTHORITY
if [[ -e /tmp/.X${display_number}-lock || -S /tmp/.X11-unix/X${display_number} ]] ||
   xdpyinfo >/dev/null 2>&1; then
    echo "Display $DISPLAY is already in use." >&2
    exit 1
fi

mkdir -p base drawings
Xvfb "$DISPLAY" -screen 0 1024x768x24 -nolisten tcp > xvfb.log 2>&1 &
xvfb_pid=$!
emulator_pid=
cleanup() {
    if [[ -n $emulator_pid ]]; then
        kill "$emulator_pid" 2>/dev/null || true
        wait "$emulator_pid" 2>/dev/null || true
    fi
    kill "$xvfb_pid" 2>/dev/null || true
    wait "$xvfb_pid" 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 143' TERM INT
hidden_ready "$display_number"
kill -0 "$xvfb_pid"

"$repo/shared/amiga/root/usr/bin/fs-uae" \
    --base-dir="$work/base" --amiga-model=A1200 --kickstart-file="$repo/shared/amiga/KICK31.ROM" \
    --chip-memory=2048 --fast-memory=8192 --hard-drive-0="$work/system" --hard-drive-0-label=System \
    --hard-drive-1="$work/drawings" --hard-drive-1-label=Drawings --hard-drive-1-boot-priority=-128 \
    --fullscreen=1 --window-width=1024 --window-height=768 --volume=0 \
    --automatic-input-grab=1 --initial-input-grab=1 > emulator.log 2>&1 &
emulator_pid=$!
while kill -0 "$emulator_pid" 2>/dev/null && [[ ! -e stop ]]; do
    sleep .3
done
if [[ ! -e stop ]]; then
    wait "$emulator_pid"
fi
