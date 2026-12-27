#!/usr/bin/env bash
set -euo pipefail
tools=$(cd -- "$(dirname -- "$0")" && pwd -P)
command=$1
shift
args=(k:Insert)
# SDL's top-row minus arrives as slash on this display. The keypad minus is literal.
while [[ $command == *-* ]]; do
    prefix=${command%%-*}
    if [[ -n $prefix ]]; then args+=("t:$prefix"); fi
    args+=(k:KP_Subtract)
    command=${command#*-}
done
if [[ -n $command ]]; then args+=("t:$command"); fi
"$tools/input.sh" "${args[@]}" k:Return "$@"
