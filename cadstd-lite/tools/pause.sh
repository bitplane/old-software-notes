#!/bin/bash
# pause.sh on|off - freezes or wakes every process of this prefix (and no others)
P=$HOME/tmp/cadstd-lite-learn/prefix; s=STOP; [ "$1" = off ] && s=CONT
for p in /proc/[0-9]*; do tr '\0' '\n' <$p/environ 2>/dev/null | grep -qx "WINEPREFIX=$(readlink -f $P)\|WINEPREFIX=$P" && c=$(cat $p/comm) && case $c in bash|sh|pause*|tr|grep) ;; *) kill -$s ${p#/proc/} 2>/dev/null;; esac; done
cd $P/..; [ $s = STOP ] && touch paused || rm -f paused; true
