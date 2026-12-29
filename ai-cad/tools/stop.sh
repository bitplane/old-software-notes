#!/usr/bin/env bash
# Inside tools/box. Stops the emulator started by start.sh (by id); "all" also stops openbox and Xvfb.
W=$HOME/tmp/oc-learn-ai-cad
k() { [ -f "$W/$1.pid" ] && p=$(cat "$W/$1.pid") && kill "$p" 2>/dev/null; rm -f "$W/$1.pid"; }
k dosbox; sleep 1
[ "${1-}" = all ] && { k openbox; k xvfb; }
true
