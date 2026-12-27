#!/usr/bin/env bash
set -euo pipefail

if (( $# != 4 )); then
  echo "Usage: $0 WORKSHOP WORK_DIRECTORY HIDDEN_DISPLAY_NUMBER rehearse|record" >&2
  exit 2
fi
workshop=$(realpath "$1")
work=$(realpath -m "$2")
display=$3
mode=$4
scripts=$(cd "$(dirname "$0")" && pwd)
plan="$scripts/../plan"
if [[ ! -x "$plan/start-amiga.sh" ]]; then
  plan="$workshop/programs/ultradesign/new/film/plan"
fi
mkdir -p "$work"
"$plan/start-amiga.sh" "$workshop" "$work" "$display" &
launcher=$!
cleanup() {
  kill "$launcher" 2>/dev/null || true
  wait "$launcher" 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
export DISPLAY=":$display"
for (( attempt=0; attempt<80; attempt++ )); do
  kill -0 "$launcher"
  if xdotool search --onlyvisible --class fs-uae >/dev/null 2>&1; then
    break
  fi
  sleep .25
done
# Wait for the title drawing to finish and for the emulator notice to clear.
sleep 25
"$scripts/draw.py" "$DISPLAY" "$work/$mode" "$mode"
