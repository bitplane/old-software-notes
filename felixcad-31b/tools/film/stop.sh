#!/bin/bash
W=$(cd "$(dirname "$0")/.." && pwd)
for f in sandbox openbox xvfb; do [ -f $W/$f.pid ] && kill $(cat $W/$f.pid) 2>/dev/null; sleep 2; done
