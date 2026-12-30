#!/usr/bin/env bash
# (inside the box) start DFXPORT and export GUARD.DWG to GUARD.ASC, then stop.
W=~/work/drafix-atari
$W/tools/stop.sh; AUTO='C:\DFXPORT.TOS' $W/tools/session.sh; sleep 15
cd $W/tools && timeout 100 python3 -c 'import dfx
dfx.REC=False; dfx.ev("x"); dfx.wait(100); dfx.typ("e"); dfx.wait(100); dfx.typ("GUARD.DWG\n"); dfx.wait(100); dfx.shot("x1"); dfx.typ("GUARD.ASC\n"); dfx.wait(300); dfx.shot("x2")'
$W/tools/stop.sh
