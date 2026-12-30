#!/bin/bash
W=~/work/home-plan-dos
kill "$(cat $W/dbx.pid)"; sleep 1; [ "$1" = all ] && kill "$(cat $W/xvfb.pid)"; true
