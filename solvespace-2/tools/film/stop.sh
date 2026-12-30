#!/bin/bash
W=${W:-~/work/solvespace-2}
for f in app openbox xvfb; do if [ -f $W/$f.pid ]; then p=$(cat $W/$f.pid); [ $f = app ] && kill -TERM -- -$p 2>/dev/null; kill $p 2>/dev/null; fi; sleep 1; done
rm -f $W/app.pid $W/openbox.pid $W/xvfb.pid
