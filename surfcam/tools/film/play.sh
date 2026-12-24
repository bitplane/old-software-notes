#!/bin/bash
# play.sh SCENE... [film] - copy the scenes over, play them, fetch the overviews
cd ~/tmp/surfcam-film; scp -q film/*.py film/scenes.txt brett:tmp/surfcam-film/film/ 2>/dev/null
ssh brett "cd ~/tmp/surfcam-film; timeout 170 python3 film/sc.py $*" 2>&1 | grep -v -i 'port\|bind\|forward'
for s in "$@"; do [ $s = film ] || scp -q brett:tmp/surfcam-film/shots/$s-sheet.png shots/ 2>/dev/null; done
