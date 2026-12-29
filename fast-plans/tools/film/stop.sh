#!/bin/bash
W=$(dirname "$(dirname "$(readlink -f "$0")")")
for f in sandbox openbox xvfb; do [ -s $W/$f.pid ] && kill $(cat $W/$f.pid) 2>/dev/null; : > $W/$f.pid; sleep 1; done
