#!/bin/bash
# speak.sh SCRIPT OUTDIR (on the host): one wav per line of script.txt, with SHOP set to the workshop folder
mkdir -p "$2"; grep ' | ' "$1" | while read -r id bar text; do "${SHOP:?}/shared/voice/speak" "$2/$id.wav" "$text"; done
