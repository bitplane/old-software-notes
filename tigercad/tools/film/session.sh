#!/bin/bash
# Run inside tools/box. All Wine commands stay in the job's network-isolated sandbox.
set -euo pipefail
shop=$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd)
work=${TIGER_WORK:-~/work/tigercad}
number=${TIGER_DISPLAY:-1540}
export DISPLAY=:$number
export WINEPREFIX=$work/prefix WINEDEBUG=-all
sandbox=("$shop/tools/sandbox" --display "$number" "$work" --)
cd "$work"
case ${1:-} in
  display)
    [[ $number == 154[0-9] ]]
    [[ ! -S /tmp/.X11-unix/X$number && ! -e .xvfb.pid ]]
    setsid Xvfb "$DISPLAY" -screen 0 960x540x24 -nolisten tcp -extension MIT-SHM >xvfb.log 2>&1 </dev/null &
    echo "$!" >.xvfb.pid
    source "$shop/shared/tools/hidden-display.sh"
    hidden_ready "$number"
    ;;
  install)
    "${sandbox[@]}" bash -eu -c '
      wineboot -i
      wineserver -w
      wine reg add "HKCU\Software\Wine\X11 Driver" /v UseEGL /t REG_SZ /d N /f
      wine reg add "HKCU\Software\Wine\X11 Driver" /v GrabPointer /t REG_SZ /d N /f
      cp "$1/shared/screening/cad-screen/box/pfx/drive_c/windows/syswow64/MFC42.DLL" "$WINEPREFIX/drive_c/windows/syswow64/"
      wine "$1/programs/tigercad/original/TigerCadInstaller.exe" /S
      wineserver -w
      mkdir -p "$WINEPREFIX/drive_c/draw"
    ' _ "$shop"
    ;;
  app)
    [[ ! -e .app.pid ]]
    setsid "${sandbox[@]}" bash -eu -c '
      cd "$WINEPREFIX/drive_c/draw"
      wine explorer /desktop=TigerCad,960x540 "C:\Program Files (x86)\TigerCad\tigercad.exe" "$@"
      wineserver -w
    ' _ "${@:2}" >app.log 2>&1 </dev/null &
    echo "$!" >.app.pid
    ;;
  ready)
    for _ in $(seq 60); do
      if xdotool search --onlyvisible --name 'TigerCad from' >/dev/null 2>&1; then
        xdotool mousemove 659 403 click 1
        break
      fi
      sleep .25
    done
    for _ in $(seq 60); do
      if xdotool search --onlyvisible --name 'TigerCad - \[' >/dev/null 2>&1; then
        sleep 1
        if xdotool search --onlyvisible --name '^TigerCad Help$' >/dev/null 2>&1; then
          xdotool mousemove 810 318 click 1 key alt+F4
        fi
        exit
      fi
      sleep .25
    done
    echo "TigerCad's drawing window did not open" >&2
    exit 1
    ;;
  reopen)
    xdotool key ctrl+o
    sleep .6
    xdotool type 'C:\draw\funnel-shelf.tgc'
    xdotool key Return
    for _ in $(seq 40); do
      active=$(xdotool getwindowfocus getwindowname || true)
      if [[ $active == 'TigerCad - [funnel-shelf.tgc]' ]]; then
        xdotool key z Escape Escape mousemove 558 59 key x
        sleep .5
        xdotool type '0 0'
        xdotool key Return Escape Escape
        sleep .5
        import -window root "$work/reopened.png"
        exit
      fi
      sleep .25
    done
    echo "The saved shelf did not reopen. Active window is $active" >&2
    exit 1
    ;;
  stop-app|stop-display)
    if [[ $1 == stop-app ]]; then pidfile=.app.pid; expected=sandbox; else pidfile=.xvfb.pid; expected="Xvfb :$number"; fi
    read -r pid < "$pidfile"
    cmd=$(ps -p "$pid" -o args= || true)
    if [[ $cmd == *"$expected"* ]]; then
      kill "$pid"
    elif [[ -n $cmd ]]; then
      echo "PID $pid now belongs to another command" >&2
      exit 1
    fi
    rm -- "$pidfile"
    ;;
  *) echo "Usage: session.sh {display|install|app [file]|ready|reopen|stop-app|stop-display}" >&2; exit 2;;
esac
