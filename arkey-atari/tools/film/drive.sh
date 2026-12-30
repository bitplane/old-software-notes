#!/bin/bash
# Run inside tools/box. Pass commands for the workshop's ARKEY mouse driver.
set -euo pipefail
shop=$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd)
export ARKDISP=${ARKDISP:-1550}
export W=${W:-~/work/arkey-atari}
export RUN=$W/run2
export SPEED=${SPEED:-1.2}
exec python3 "$shop/programs/arkey-atari/new/notes/tools/drive.py" "$@"
