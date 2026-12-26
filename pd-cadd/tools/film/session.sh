#!/usr/bin/env bash
# Start and stop a private emulator for a recording or a reopen check.
set -euo pipefail
scripts=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
workshop=${1:?Give the workshop root}
work=${2:?Give a private working directory}
n=${3:?Give an assigned display number from 910 through 919}
mode=${4:?Give record or reopen}
[[ $n =~ ^91[0-9]$ ]]
program=$workshop/programs/pd-cadd/new
mkdir -p "$work"
work=$(cd -- "$work" && pwd)
case $mode in
    record)
        mkdir "$work/take"
        box=$work/take/dosbox
        cp -a "$program/setup" "$box"
        pdc=$box/dos/PDC
        cp "$program"/film/plan/inputs/*.DI "$pdc/"
        mkdir -p "$pdc/SCRIPT"
        ;;
    reopen)
        box=$work/reopen
        [[ ! -e $box ]]
        cp -a "$program/setup" "$box"
        pdc=$box/dos/PDC
        mkdir -p "$pdc/BLK" "$pdc/SCRIPT"
        source_pdc=$work/take/dosbox/dos/PDC
        cp "$source_pdc/POTBOARD.DWG" "$pdc/"
        cp "$source_pdc/HANDHOLD.BLK" "$pdc/BLK/"
        cp "$source_pdc/SCRIPT/BOARDPTS.DO" "$pdc/SCRIPT/"
        ;;
    *) echo "Use record or reopen" >&2; exit 2 ;;
esac
"$box/tools/desk.sh" "$n" &
launcher=$!
cleanup() {
    kill "$launcher" 2>/dev/null || true
    wait "$launcher" 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
display=:$n
for _ in $(seq 60); do
    kill -0 "$launcher" 2>/dev/null || { wait "$launcher"; exit 1; }
    window=$(DISPLAY=$display xdotool search --onlyvisible --name '^PD CADD - DOSBox-X' 2>/dev/null || true)
    if [[ -n $window ]] && DISPLAY=$display xdotool getwindowgeometry --shell "$window" | rg -q '^HEIGHT=480$'; then
        break
    fi
    sleep .2
done
sleep 2
case $mode in
    record) python3 -B "$scripts/record.py" "$display" "$work/take" "$work/voice" ;;
    reopen) python3 -B "$scripts/reopen.py" "$display" "$program/notes/tools/pd-cadd.py" "$source_pdc" "$work/pictures" ;;
esac
