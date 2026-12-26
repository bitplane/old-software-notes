#!/usr/bin/env bash
# Use an already running private Xvfb/Openbox display and Wine prefix.
set -euo pipefail
: "${DISPLAY:?Set to an assigned hidden display}"
: "${WINEPREFIX:?Set to the private MINOS prefix}"
[[ $DISPLAY =~ ^:87[0-9]$ ]]
shots=$(realpath "$1")
mkdir -p "$shots"
cd "$WINEPREFIX/drive_c/Program Files/Minos"

open_one() {
    local code=$1 file=$2 out=$3 minos_pid main picker
    wine start /wait /d 'C:\Program Files\Minos' mfw.exe > "$shots/$out.log" 2>&1 &
    minos_pid=$!
    main=$(timeout 18 xdotool search --sync --onlyvisible --name '^MINOS by' | head -n1)
    xdotool windowactivate --sync "$main"
    sleep .45
    xdotool type -- "$code"
    xdotool key Return
    picker=$(timeout 6 xdotool search --sync --onlyvisible --name '^Open$' | head -n1)
    xdotool windowactivate --sync "$picker"
    xdotool key ctrl+a
    xdotool type -- "C:\\WORK\\$file"
    xdotool mousemove 375 220 click 1
    sleep 1.4
    if xdotool search --onlyvisible --name '^Open$' >/dev/null; then
        echo "Open dialog still visible after opening $file" >&2
        return 1
    fi
    xdotool mousemove 411 24
    import -window root -crop 1152x842+0+22 +repage "$shots/$out.png"
    xdotool key Escape
    xdotool windowactivate --sync "$main" key Alt+F4
    sleep .65
    if kill -0 "$minos_pid" 2>/dev/null; then
        xdotool key Return
    fi
    wait "$minos_pid"
}

open_one -REST post-foot-fitted.ids reopened-fitted
open_one -REST post-foot-apart.ids reopened-apart
open_one '-IGS>' post-foot-apart.igs reopened-iges
