#!/usr/bin/env bash
# Reopen VENT from the saved take's floppy in a separate DRAW session.
set -euo pipefail
tools=$(cd -- "$(dirname -- "$0")" && pwd)
setup=$(realpath -- "${1:?supply the take setup directory}")
display=${2:?supply an assigned unused hidden display number}
[[ $display =~ ^89[0-9]$ ]] || exit 2
export DISPLAY=":$display" XAUTHORITY="$setup/Xauthority.$display"

(cd "$setup" && exec bash ./start.sh "$display" 90) > cold-emulator.log 2>&1 &
launcher=$!
trap 'kill -TERM "$launcher" 2>/dev/null || true; wait "$launcher" 2>/dev/null || true' EXIT
for ((tries=0; tries<50; tries++)); do
    kill -0 "$launcher" 2>/dev/null || exit 1
    if xdotool search --name '^Cascade DRAW - DOSBox-X' >/dev/null 2>&1; then
        break
    fi
    sleep .2
done
sleep .75
bash "$tools/ui.sh" keys Return 1 0 v e n t Return ctrl+j
sleep .85
bash "$tools/ui.sh" keys Escape
sleep .7
bash "$tools/ui.sh" keys 9 0 9 9
sleep .6
bash "$tools/ui.sh" shot cold-reopen
bash "$tools/ui.sh" keys Escape
sleep .55
bash "$tools/ui.sh" keys 9 4 1 7 || ! kill -0 "$launcher" 2>/dev/null
sleep 1
if kill -0 "$launcher" 2>/dev/null; then
    bash "$tools/ui.sh" keys 1 7 || ! kill -0 "$launcher" 2>/dev/null
fi
wait "$launcher"
trap - EXIT
