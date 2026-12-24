#!/bin/bash
# look.sh NAME... - open each c:\work file in the program, fit it, and put the pictures side by side
A=(); for f in "$@"; do A+=("k:Escape k:Escape get:$( [[ $f = *:* ]] && echo "${f//\\/\\\\}" || echo "c:\\\\work\\\\$f") g:df w:${W:-1}"); done
"$(dirname "$0")"/go.sh -s ${S:-460x460} "${A[@]}"
