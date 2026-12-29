#!/bin/bash
# run after quitting Easymodel (Alt+F, Up, Enter): stops our openbox and Xvfb by process id
W=${W:-$HOME/work/easymodel}
for f in openbox xvfb; do [ -f $W/$f.pid ] && kill "$(cat $W/$f.pid)"; rm -f $W/$f.pid; done
sleep 1
ps -ef | grep -E "[o]c-try-easymodel|[X]vfb :${D:-118}" || echo "nothing of ours running"
