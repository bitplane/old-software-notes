#!/bin/bash
# open.sh NAME : open C:\t\NAME.ipf. A full path typed in the Open box says "File not found.": go to the folder first.
cd ~/work/inquire-design
bash scripts/dismiss.sh
bash scripts/x.sh "k Return" "k Escape" "k ctrl+o" "w 2" "k End" "k shift+Home" "t C:\\t\\" "k Return" "w 1" "k End" "k shift+Home" "t $1.ipf" "k Return" "w 4"
bash scripts/dismiss.sh
