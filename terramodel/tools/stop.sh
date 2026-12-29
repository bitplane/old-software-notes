#!/bin/bash
# run in the box: stops the sandboxed Wine session by the id saved at its start
W=$HOME/work/terramodel
[ -f $W/tm.pid ] && kill $(cat $W/tm.pid) 2>/dev/null; sleep 3
