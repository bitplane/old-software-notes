#!/bin/bash
# SolveSpace 2.0 in Wine on a hidden display. Run: tools/box bash THIS/start.sh   (DISP=114 to choose the display)
# Needs solvespace.exe (programs/solvespace-2/original) in $W/unpack; default W is the job's work folder.
shop=$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd); D=${DISP:-114}
W=${W:-$HOME/work/solvespace-2}
. "$shop/shared/tools/hidden-display.sh"
mkdir -p "$W/home" "$W/shots" "$W/unpack"
[ -f "$W/unpack/solvespace.exe" ] || cp "$shop/programs/solvespace-2/original/solvespace.exe" "$W/unpack/"
if ! xdpyinfo -display :$D >/dev/null 2>&1; then
    setsid Xvfb :$D -screen 0 1280x800x24 +extension GLX -nolisten tcp > "$W/xvfb.log" 2>&1 < /dev/null &
    echo $! > "$W/xvfb.pid"; hidden_ready $D || exit 1
    DISPLAY=:$D setsid openbox > "$W/openbox.log" 2>&1 < /dev/null &
    echo $! > "$W/openbox.pid"; sleep 1
fi
export WINEPREFIX=$W/wineprefix WINEDEBUG=-all
P=$WINEPREFIX/drive_c/ss
cat > "$W/run-inside.sh" <<EOS
[ -d "$WINEPREFIX/drive_c" ] || { wineboot -i; wineserver -w; }
mkdir -p "$P"; [ -f "$P/solvespace.exe" ] || cp "$W/unpack/solvespace.exe" "$P/"
cd "$P" && exec wine solvespace.exe $1
EOS
setsid "$shop/tools/sandbox" --display $D "$W" -- bash "$W/run-inside.sh" > "$W/wine.log" 2>&1 < /dev/null &
echo $! > "$W/app.pid"
# Lay the two windows side by side: drawing 800x700 at the left, the text "Browser" at the right.
export DISPLAY=:$D
for n in $(seq 60); do sleep 1; T=$(xdotool search --name 'SolveSpace - Browser' | tail -1); M=$(xdotool search --onlyvisible --name '^SolveSpace - .*(saved|slvs)'); [ -n "$T" ] && [ -n "$M" ] && break; done
sleep 2; xdotool windowsize $M 790 730 windowmove $M 0 0; xdotool windowsize $T 470 730 windowmove $T 800 0; sleep 1
