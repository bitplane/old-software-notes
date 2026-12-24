#!/bin/bash
# make.sh NAME - join the film on the other computer, count its flashes, make and fetch the sheets of pictures with words
cd ~/tmp/surfcam-film; scp -q film/* brett:tmp/surfcam-film/film/ 2>/dev/null; scp -q plan/script.txt brett:tmp/surfcam-film/plan/ 2>/dev/null
ssh brett "cd ~/tmp/surfcam-film; nice python3 film/cut.py work/$1.mp4 | grep -v ^passes; ls -la work/$1.mp4; nice python3 film/flash.py work/$1.mp4; nice python3 film/sheet.py work/$1.mp4" 2>&1 | grep -v -i 'port\|bind\|forward'
scp -q "brett:tmp/surfcam-film/work/w?.png" work/ 2>/dev/null
