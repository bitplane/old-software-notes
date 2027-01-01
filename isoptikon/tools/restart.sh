#!/bin/bash
W=~/work/isoptikon; cd $W; bash tree.sh CONT; bash tree.sh TERM; sleep 2; bash tree.sh KILL; sleep 1; bash start.sh
