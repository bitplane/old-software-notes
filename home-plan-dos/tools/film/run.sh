#!/bin/bash
D=~/work/home-plan-dos; cd $D; [ -f hd/home31/SCOW.PLN ] && mv hd/home31/SCOW.PLN out/SCOW-$(date +%H%M%S).PLN
bash scr/fresh.sh && python3 -u scr/take.py "$@" >$D/take.log 2>&1; echo done >>$D/take.log
