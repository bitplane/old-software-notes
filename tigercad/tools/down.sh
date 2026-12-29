#!/bin/bash
. ${W:-$HOME/work/tigercad}/tools/lib.sh
cont; run stop 'wineserver -k; echo ok'; sleep 2
kill $(cat $W/sandbox.pid) 2>/dev/null; sleep 1; kill $(cat $W/xvfb.pid) 2>/dev/null; sleep 1
ps -o pid,stat,args -p $(cat $W/sandbox.pid),$(cat $W/xvfb.pid) | cut -c1-80; echo down
