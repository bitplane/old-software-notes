#!/bin/bash
# SolveSpace 2.0 in Wine on hidden display :318. Run with tools/box. Needs $W/unpack/solvespace.exe
shop=$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd); D=318; W=~/work/solvespace-2; [ -d $W ] || W=~/work/solvespace-2
W=$(readlink -f $W); case $W in "$HOME"/*) ;; *) W=${W:-~/work/solvespace-2};; esac
. "$shop/shared/tools/hidden-display.sh"
if ! timeout 10 xdpyinfo -display :$D >/dev/null 2>&1; then
    setsid Xvfb :$D -screen 0 1280x720x24 +extension GLX -extension MIT-SHM -nolisten tcp > "$W/xvfb.log" 2>&1 < /dev/null &
    echo $! > "$W/xvfb.pid"; hidden_ready $D || exit 1
    DISPLAY=:$D setsid openbox > "$W/openbox.log" 2>&1 < /dev/null &
    echo $! > "$W/openbox.pid"; sleep 2
fi
export WINEPREFIX=$W/wineprefix WINEDEBUG=-all
P=$WINEPREFIX/drive_c
cat > "$W/run-inside.sh" <<EOS
if [ ! -f "$W/prefix-ok" ]; then
  wineboot -i; wineserver -w
  wine reg add 'HKCU\\Software\\Wine\\X11 Driver' /v GrabPointer /d N /f
  wine reg add 'HKCU\\Software\\Wine\\X11 Driver' /v UseEGL /d N /f
  wineserver -w
  cp /usr/share/fonts/truetype/liberation*/LiberationSans-Regular.ttf "$P/windows/Fonts/arial.ttf"
  touch "$W/prefix-ok"
fi
mkdir -p "$P/ss" "$P/Shop"; cp -n "$W/unpack/solvespace.exe" "$P/ss/"
cd "$P/Shop" && exec wine 'C:\\ss\\solvespace.exe'
EOS
setsid timeout 3000 "$shop/tools/sandbox" --display $D "$W" -- bash "$W/run-inside.sh" > "$W/wine.log" 2>&1 < /dev/null &
echo $! > "$W/app.pid"
export DISPLAY=:$D
for n in $(seq 180); do sleep 1; T=$(timeout 5 xdotool search --name 'SolveSpace - Browser' | tail -1); M=$(timeout 5 xdotool search --onlyvisible --name '^SolveSpace - .*(saved|slvs)'); [ -n "$T" ] && [ -n "$M" ] && break; done
[ -n "$M" ] || { echo "no window"; exit 1; }
sleep 3
T=$(timeout 5 xdotool search --name 'SolveSpace - Browser' | tail -1); M=$(timeout 5 xdotool search --onlyvisible --name '^SolveSpace - .*(saved|slvs)' | tail -1)
xdotool windowsize $M 846 692 windowmove $M 0 0 windowsize $T 426 692 windowmove $T 852 0; sleep 2
xdotool windowmove $M 0 24 windowmove $T 854 24; sleep 1; xdotool windowsize $M 846 660 windowsize $T 420 660; sleep 1
xdotool mousemove 500 400 key f; sleep 3
import -window root "$W/shots/start.png"
