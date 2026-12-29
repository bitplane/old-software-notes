#!/bin/bash
# save.sh NAME : File > Save As NAME (8.3 name, goes to C:\BTW\3DLAND\BIN)
G="$(dirname "$(readlink -f "$0")")/g.py"
"$G" key alt+f : key a : sleep 2 : key ctrl+a : type "$1" : key Return : sleep 3
