#!/bin/bash
# go.sh LOG SCRIPT.py [args], from outside the box, with W and SHOP set (see run.sh). Order: boot.py (makes main0.vsf),
# voice the lines of script.txt into voice/ID.wav, film.py, reopen.py; then in the box: python3 -I render.py OUT.mp4
L=$1; shift
"$SHOP/tools/box" env T=${T:-900} W="$W" SHOP="$SHOP" bash "$W/run.sh" "$@" >"$W/$L.log" 2>&1 </dev/null; tail -${N:-40} "$W/$L.log"
