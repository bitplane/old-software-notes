#!/bin/bash
# start the hidden display and the program (the demo main window, without the welcome menu).
# start.sh [welcome]    "welcome" starts BoutiqueDemoWelcome.exe, the shortcut's target
. "$(dirname "$0")/env.sh"
"$(dirname "$0")/xvfb.sh" || exit 1
exe='C:\BoutiqueDemo\Boutique20Demo.exe'
[ "$1" = welcome ] && exe='C:\BoutiqueDemo\BoutiqueDemoWelcome.exe'
(nwine "$exe" >"$PM_WORK/run.log" 2>&1 &)
for i in $(seq 30); do
    sleep 1
    xdotool search --onlyvisible --name . >/dev/null 2>&1 && break
done
sleep 8
"$(dirname "$0")/shot.sh" start
