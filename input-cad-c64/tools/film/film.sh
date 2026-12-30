#!/bin/bash
# film.sh CH... : record chapters in the box
exec timeout 1810 ~/oldcad-data/tools/box timeout 1800 python3 -I ~/work/input-cad-c64/scripts/ask.py film.py "$@"
