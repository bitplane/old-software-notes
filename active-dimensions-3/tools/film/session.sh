#!/usr/bin/env bash
# Run through tools/box. The window manager and all Wine processes are job-local.
set -euo pipefail
film=$(cd "$(dirname "$(readlink -f "$0")")/.." && pwd)
shop=$(cd "$film/../../../.." && pwd)
display=${AD3_DISPLAY:-1560}
export DISPLAY=:$display
work=~/work/active-dimensions-3
sandbox=("$shop/tools/sandbox" --display "$display")
if [[ ${1:-} == --inside-sandbox ]]; then
    shift
    work=$PWD
    [[ $HOME == "$work/home" && $(uname -n) == pc ]]
    sandbox=()
fi
mkdir -p "$work"/{app,files,shots}
cd "$work"
export WINEPREFIX="$work/wine" WINEDEBUG=-all
app_pid= wm_pid= x_pid=
cleanup() {
    for pid in "$app_pid" "$wm_pid" "$x_pid"; do
        if [[ -n $pid ]]; then kill "$pid" 2>/dev/null || true; fi
    done
}
trap cleanup EXIT
trap 'exit 143' TERM INT

[[ ! -S /tmp/.X11-unix/X$display ]] || { echo "Display $display already in use" >&2; exit 1; }
unzip -oq "$shop/programs/active-dimensions-3/original/ad3cad/ad3cad22.zip" -d app
[[ -d /tmp/.X11-unix ]] || mkdir -m 1777 /tmp/.X11-unix
Xvfb "$DISPLAY" -screen 0 800x600x24 -nolisten tcp -extension GLX >xvfb.log 2>&1 &
x_pid=$!
for i in {1..50}; do
    if xdpyinfo >/dev/null 2>&1; then break; fi
    kill -0 "$x_pid"
    sleep .1
done
openbox >openbox.log 2>&1 &
wm_pid=$!
for i in {1..50}; do
    if xprop -root _NET_SUPPORTING_WM_CHECK | grep -q 'window id'; then break; fi
    kill -0 "$wm_pid"
    sleep .1
done
run=(sh -c)
if (( ${#sandbox[@]} )); then
    run=("${sandbox[@]}" "$work" -- sh -c)
fi
if [[ ! -f wine/system.reg ]]; then
    timeout 150 "${run[@]}" 'wineboot -i && wineserver -w' >wineboot.log 2>&1
fi
ln -sfn ../../files wine/dosdevices/d:
"${run[@]}" 'cd app; wine Outline.exe & outline=$!; wine Ad3cad.exe & editor=$!; wait "$outline" "$editor"' >wine.log 2>&1 &
app_pid=$!
if [[ $# -gt 0 ]]; then
    python3 "$film/scripts/$1" "${@:2}"
else
    wait "$app_pid"
fi
