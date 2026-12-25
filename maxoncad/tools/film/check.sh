#!/bin/bash
# check.sh - waits until the film is encoded, then checks flashes, size and loudness on the emulator machine, makes stills and fetches all
cd ~/tmp/maxoncad-film; S="ssh -o ClearAllForwardings=yes -o ControlPath=$HOME/tmp/maxoncad-learn/work/ssh.sock"; t=0
until $S $EMU_HOST 'grep -q FINISHED ~/tmp/maxoncad-film/cut.log'; do sleep 10; t=$((t+10)); [ $t -gt 1500 ] && { echo too long; exit 1; }; done
$S $EMU_HOST 'cd ~/tmp/maxoncad-film; grep "encoder\|length" cut.log | cut -c1-90; python3 flash.py final/film.mp4; bash stills.sh final/film.mp4 2; python3 words.py final/film.mp4; ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt,color_space:format=duration,size -of compact final/film.mp4; ffmpeg -hide_banner -i final/film.mp4 -af ebur128=peak=true -vn -f null - 2>&1 | grep "I:\|Peak:"'; rsync -rq -e "$S" $EMU_HOST:tmp/maxoncad-film/sheets/ sheets/; rsync -q -e "$S" $EMU_HOST:tmp/maxoncad-film/final/film.mp4 $EMU_HOST:tmp/maxoncad-film/timeline.json .
echo CHECKED
