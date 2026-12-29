#!/bin/bash
# inside tools/box: leave ME10 (EXIT, CONFIRM), then stop the window manager and display that x.sh started
T=$(cd "$(dirname "$0")" && pwd); . $T/env.sh
bash $T/cmd.sh exit 'END' 'EXIT' 'CONFIRM' >/dev/null; sleep 5
kill $(cat $J/openbox.pid) $(cat $J/xvfb.pid) 2>/dev/null
