#!/bin/bash
# runs inside tools/sandbox: executes each cmd/*.sh dropped in the work folder
W=$HOME/..; export WINEPREFIX=$W/wp WINEDEBUG=-all
while true; do
  for c in $W/cmd/*.sh; do [ -e "$c" ] || continue; mv "$c" "${c%.sh}.run"; setsid bash "${c%.sh}.run" > "${c%.sh}.log" 2>&1 & done
  sleep 0.5
done
