#!/bin/bash
# key.sh KEY...   (xdotool names: Return Escape Tab alt+f ctrl+s Down)
. "$(dirname "$0")/env.sh"
for k in "$@"; do xdotool key "$k"; sleep 0.25; done
