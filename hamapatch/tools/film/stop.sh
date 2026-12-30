#!/bin/bash
# stops only this film's program (by the sandbox's process number); "all" stops the display too
W=$(cd "$(dirname "$0")/.." && pwd)
p=$(cat $W/sandbox.pid 2>/dev/null); [ -n "$p" ] && kill -0 $p 2>/dev/null && kill $p
for i in $(seq 40); do kill -0 ${p:-0} 2>/dev/null || break; sleep .25; done
if [ "$1" = all ]; then p=$(cat $W/xvfb.pid 2>/dev/null); [ -n "$p" ] && kill $p; fi
true
