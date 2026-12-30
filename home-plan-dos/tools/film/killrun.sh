#!/bin/bash
B=~/oldcad-data/tools/box
$B bash -c 'ps -eo pid,args | grep "oc-film-home-plan-dos/scr/take.py\|scr/run.sh [a-z][0-9]\|python3 -u scr/take.py [a-z][0-9] [a-z][0-9]" | grep -v "grep\|podman"' | awk '{print $1}' > .kill; cat .kill; while read p; do $B kill $p </dev/null; done < .kill
