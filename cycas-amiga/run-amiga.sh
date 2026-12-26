#!/usr/bin/env bash
# Run from the workshop tree. Usage: run-amiga.sh WORK_FOLDER [DISPLAY_NUMBER]
set -euo pipefail

if [[ $# -lt 1 || $# -gt 2 ]]; then
    echo "Usage: $0 WORK_FOLDER [DISPLAY_NUMBER]" >&2
    exit 2
fi

package_dir=$(cd "$(dirname "$0")/.." && pwd)
repo_dir=$(cd "$package_dir/../.." && pwd)
session_dir=$(realpath -m "$1")
display_number=${2:-679}
if [[ ! $display_number =~ ^[1-9][0-9]{2,4}$ ]]; then
    echo "Use a dedicated hidden X display number of at least 100." >&2
    exit 2
fi
if [[ -e /tmp/.X11-unix/X$display_number || -e /tmp/.X$display_number-lock ]]; then
    echo "Display :$display_number is already in use." >&2
    exit 1
fi

installer=$package_dir/original/x/Cycas178_EN/Cycas1.78_EN_Install
amiga=$repo_dir/shared/amiga
system_source=$repo_dir/shared/screening/cad-screen/amiga/sys

if [[ ! -d $session_dir/system && ! -d $session_dir/work ]]; then
    mkdir -p "$session_dir/system" "$session_dir/work/Cycas1.78" "$session_dir/work/Fixtures"
    cp -a "$system_source/." "$session_dir/system/"
    for payload in cycas_ffp cycas_fpu dat help pictures; do
        cp -a "$installer/payload-$payload/cycas1.78/." "$session_dir/work/Cycas1.78/"
    done
    cp "$installer/ReadMe" "$installer/ReadMe.info" "$installer/runhelp" "$session_dir/work/Cycas1.78/"
    cp "$installer/icons/Cycas1.78.info" "$session_dir/work/"
    mkdir -p "$session_dir/system/Locale/Catalogs/english"
    cp "$installer/cycas.catalog" "$session_dir/system/Locale/Catalogs/english/"
    cp -a "$installer/CycasN.font" "$installer/CycasN" "$session_dir/system/Fonts/"

    cat > "$session_dir/system/S/Startup-Sequence" <<'AMIGADOS'
C:SetPatch QUIET
FailAt 21
C:MakeDir RAM:T RAM:Clipboards RAM:ENV RAM:ENV/Sys
C:Copy >NIL: ENVARC: RAM:ENV ALL NOREQ
C:Assign ENV: RAM:ENV
C:Assign T: RAM:T
C:Assign CLIPS: RAM:Clipboards
C:Assign REXX: S:
C:Assign LIBS: SYS:Classes ADD
C:Assign FONTS: SYS:Fonts
C:Assign LOCALE: SYS:Locale
C:Assign PRINTERS: SYS:Devs/Printers
C:IPrefs
Path RAM: C: SYS:Rexxc SYS:System S:
C:LoadWB
Stack 30000
CD Work:Cycas1.78
Run >NIL: Cycas.FFP
EndCLI >NIL:
AMIGADOS
fi

if [[ ! -f $session_dir/system/S/Startup-Sequence || ! -f $session_dir/work/Cycas1.78/Cycas.FFP ]]; then
    echo "Incomplete session. Supply an empty work folder for a fresh installation." >&2
    exit 1
fi
mkdir -p "$session_dir/base"
. "$amiga/hidden-display.sh"
export DISPLAY=:$display_number LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=1
if [[ -f /usr/share/glvnd/egl_vendor.d/50_mesa.json ]]; then
    export __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/50_mesa.json
fi

Xvfb "$DISPLAY" -screen 0 1280x896x24 -nolisten tcp >"$session_dir/xvfb.log" 2>&1 &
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
trap 'exit 130' INT
trap 'exit 143' TERM
hidden_ready "$display_number"

"$amiga/root/usr/bin/fs-uae" \
    --base-dir="$session_dir/base" --amiga-model=A1200 --cpu=68020 --fast-memory=8192 \
    --kickstart-file="$amiga/KICK31.ROM" \
    --hard-drive-0="$session_dir/system" --hard-drive-0-label=System \
    --hard-drive-1="$session_dir/work" --hard-drive-1-label=Work \
    --fullscreen=0 --window-width=1280 --window-height=896 --stretch=1 --zoom=full \
    --texture-filter=nearest --volume=0 --automatic-input-grab=1 \
    >"$session_dir/emulator.log" 2>&1 &
emulator_pid=$!
wait "$emulator_pid"
