#!/bin/bash
# wine.sh PROGRAM [ARGS] - wine in the sandbox, display 317. Run inside tools/box.
WS=$(cat "$(dirname "$0")/../ws"); . $WS/shared/tools/hidden-display.sh
W=$(cd "$(dirname "$0")/.." && pwd)
exec $WS/tools/sandbox --display 317 $W -- env WINEPREFIX=$W/prefix WINEDEBUG=-all \
  WINEDLLOVERRIDES="winemenubuilder.exe=d;winebrowser.exe=d;mscoree=d;mshtml=d" "$@"
