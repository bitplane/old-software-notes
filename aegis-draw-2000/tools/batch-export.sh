#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
source tools/draw-ui.sh
# Start with a named native drawing open and the HP 7475A selected and the grid hidden.
for name in "$@"; do
    [[ "$name" =~ ^[A-Z]+$ ]]
    [[ ! -e "guest/$name.hpic" && ! -e "guest/$name.HPGL" ]]
    reopen "$name"
    tools/ui mousemove 480 540 sleep .2
    tools/ui shot "cold-$name"

    pick 94 78 220 132
    sleep .5
    tools/ui input 341,120,1
    sleep 1
    new_name "$name.HPGL"
    sleep 1
    [[ -s "guest/$name.HPGL" ]]
    [[ $(tail -n 1 "guest/$name.HPGL") == 'SP;PU;' ]]

    pick 94 78 220 105
    sleep 1
    new_name "$name"
    for ((attempt=0; attempt<20; attempt++)); do
        tools/ui getdisplaygeometry >/dev/null
        if ilbmtoppm "guest/$name.hpic" >/dev/null 2>"run/$name.ilbm.log"; then
            break
        fi
        sleep 1
    done
    ilbmtoppm "guest/$name.hpic" >/dev/null 2>"run/$name.ilbm.log"
    printf '%s %s %s\n' "$name" "$(wc -c < "guest/$name.HPGL")" "$(wc -c < "guest/$name.hpic")"
done
