#!/bin/bash
W=~/work/pd-cadd
kill -CONT $(pgrep -g $(cat $W/dosbox.pid)) 2>/dev/null
kill $(cat $W/dosbox.pid) 2>/dev/null
sleep 1
[ "$1" = all ] && kill $(cat $W/xvfb.pid) 2>/dev/null
true
