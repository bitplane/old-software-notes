#!/usr/bin/env bash
# Launch the emulator and keep its lifetime tied to this take.
set -euo pipefail
if (( $# < 4 )); then
  echo 'Usage: session.sh WORKDIR DISPLAY_NUMBER WORKSHOP COMMAND [ARG ...]' >&2
  exit 2
fi
scripts=$(dirname "$(realpath "$0")")
work=$1
number=$2
workshop=$3
shift 3
case "$number" in
  123[0-9]) ;;
  *) echo 'Use an assigned hidden display from :1230 to :1239.' >&2; exit 2 ;;
esac
if [[ -e "$work/tools/run_hidden.sh" ]]; then
  bash "$work/tools/run_hidden.sh" "$work" "$number" &
else
  "$scripts/setup.sh" "$work" "$number" "$workshop" &
fi
launcher=$!
cleanup() {
  if kill -0 "$launcher" 2>/dev/null; then
    kill "$launcher" 2>/dev/null || true
  fi
  wait "$launcher" 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
for attempt in {1..40}; do
  kill -0 "$launcher"
  if xdpyinfo -display ":$number" >/dev/null 2>&1; then
    break
  fi
  sleep .25
done
"$@"
