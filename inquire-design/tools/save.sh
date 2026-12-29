#!/bin/bash
# save.sh NAME : Save As C:\t\NAME
cd ~/work/inquire-design
bash scripts/dismiss.sh
bash scripts/x.sh "k Escape" "k ctrl+a" "w 2" "k End" "k shift+Home" "t C:\\t\\$1" "k Return" "w 3" "s saved_$1"
