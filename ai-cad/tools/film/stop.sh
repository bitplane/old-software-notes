#!/usr/bin/env bash
W=${W:?work folder}
k() { [ -f "$W/$1.pid" ] && p=$(cat "$W/$1.pid") && kill "$p" 2>/dev/null; rm -f "$W/$1.pid"; }
k dosbox; sleep 1
[ "${1-}" = all ] && { k openbox; k xvfb; }
true
