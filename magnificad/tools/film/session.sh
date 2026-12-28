#!/usr/bin/env bash
# Keep the private FS-UAE and Xvfb pair under one terminal session.
set -euo pipefail
root=$1
work=$2
display=$3
bash "$root/programs/magnificad/new/film/plan/run.sh" "$root" "$work" "$display" &
launcher=$!
stop() {
    kill -TERM "$launcher" 2>/dev/null || true
    wait "$launcher" 2>/dev/null || true
}
trap stop EXIT
trap 'exit 130' INT TERM
while kill -0 "$launcher" 2>/dev/null; do
    printf 'MagnifiCAD session on :%s\n' "$display"
    sleep 15
done
wait "$launcher"
