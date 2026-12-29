#!/bin/bash
# stops only the emulator sandbox and the display that s/up.sh started (inside the box)
cd ~/work/rad-cad-data; read X U < s/ids; kill $U 2>/dev/null; sleep 2; kill $X 2>/dev/null; sleep 1
for p in $X $U; do [ -d /proc/$p ] && echo "$p still there: $(tr '\0' ' ' </proc/$p/cmdline | head -c 80)" || echo "$p gone"; done
