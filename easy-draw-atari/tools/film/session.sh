#!/usr/bin/env bash
# Run a take and stop its own private emulator and X server on exit.
set -euo pipefail
[[ $# = 4 && $1 =~ ^[0-9]{2,5}$ && $2 = /* && $3 = /* ]] || {
    echo 'Usage: session.sh DISPLAY /absolute/private-take /absolute/voices both|body|opening|rehearse' >&2
    exit 2
}
tools=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
number=$1
take=$2
voices=$3
mode=$4
mkdir -p "$take"
# Hatari saves back to the file named by --memstate. Restore from a copy
# whenever the take also needs to write a new checkpoint.
if [[ -n ${EASY_STATE_PREVIOUS:-} && -n ${EASY_STATE_NEXT:-} ]]; then
    cp "$EASY_STATE_PREVIOUS" "$EASY_STATE_NEXT"
    export EASY_STATE_PREVIOUS="$EASY_STATE_NEXT"
fi
"$tools/../plan/run-hidden.sh" "$number" "$take" > "$take/launch.log" 2>&1 &
launcher=$!
cleanup() {
    kill "$launcher" 2>/dev/null || true
    wait "$launcher" 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
for ((i=0; i<80; i++)); do
    if [[ -s $take/window ]] && xwininfo -display ":$number" -id "$(cat "$take/window")" >/dev/null 2>&1; then
        break
    fi
    kill -0 "$launcher"
    sleep .2
done
if [[ -n ${EASY_STATE_PREVIOUS:-} ]]; then
    sleep 2
    if [[ -n ${EASY_STATE_NEXT:-} ]]; then
        mv "$EASY_STATE_NEXT" "$EASY_STATE_NEXT.loaded"
    fi
    # AltGr+K captured the guest before the Alt release had arrived.
    DISPLAY=:$number xdotool keydown Alt_L sleep 0.12 keyup Alt_L
else
    sleep 5
fi
args=(--part "$mode")
if [[ $mode = rehearse ]]; then args=(--rehearse); fi
if [[ -n ${EASY_FIRST_CUE:-} ]]; then args+=(--from-cue "$EASY_FIRST_CUE"); fi
if [[ -n ${EASY_LAST_CUE:-} ]]; then args+=(--to-cue "$EASY_LAST_CUE"); fi
python3 "$tools/record.py" --display ":$number" --work "${EASY_CAPTURE_DIR:-$take/capture}" --voices "$voices" "${args[@]}"
if [[ -n ${EASY_STATE_NEXT:-} ]]; then
    DISPLAY=:$number xdotool keydown Alt_R keydown k sleep 0.12 keyup k keyup Alt_R
    for ((i=0; i<25; i++)); do
        [[ -s $EASY_STATE_NEXT ]] && break
        sleep .2
    done
    [[ -s $EASY_STATE_NEXT ]]
    sleep .4
fi
