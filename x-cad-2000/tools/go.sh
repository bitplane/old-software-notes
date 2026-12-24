#!/bin/bash
# go.sh [quarter-seconds] < commands - on the emulator machine: runs AmigaDOS commands in the live session and shows what they print
cd $HOME/tmp/xcad-learn; read _ u < pids; st=$(ps -o stat= -p $u); kill -CONT $u; n=$(date +%m%d%H%M%S%N | cut -c1-13); sed -E "/>/! s|\$| >>SYS:out/$n.log|" > sys/cmd/$n; : > sys/out/$n.log; echo $n > sys/cmd/go.tmp; mv sys/cmd/go.tmp sys/cmd/go
for i in $(seq ${1:-80}); do [ -e sys/out/$n.done ] && break; sleep .25; done; sleep .1; cat sys/out/$n.log; [ -e sys/out/$n.done ] || echo "NOT DONE"
case $st in T*) kill -STOP $u;; esac
