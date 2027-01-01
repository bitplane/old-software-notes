#!/bin/bash
# open.sh 'C:\dir\NAME.FEM' SHOT - fresh start with the file on the command line, picture
. ~/work/cadre/s/env.sh; cd $W; tree -KILL; sleep 1; start.sh "$1"; m k:Return w:.5 settle; m k:Return w:.5 settle; shot $2
