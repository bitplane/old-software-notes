S=~/oldcad-data; W=~/work/introcad-data; cd $W; bash $W/stop.sh; rm -f w2/conv.done; . $S/shared/tools/hidden-display.sh
setsid Xvfb :215 -screen 0 1920x1200x24 -nolisten tcp >xvfb.log 2>&1 & echo $! >xvfb.pid; hidden_ready 215 || exit 1
setsid $S/tools/sandbox --display 215 $W -- env LIBGL_ALWAYS_SOFTWARE=1 SDL_AUDIODRIVER=dummy fs-uae --base_dir=$W/base --amiga_model=A1200 --kickstart_file=$S/shared/amiga/KICK31.ROM --fast_memory=8192 --hard_drive_0=$W/conv --hard_drive_0_label=Conv --hard_drive_1=$W/w2 --hard_drive_1_label=Work --hard_drive_1_priority=-128 --volume=0 >uae.log 2>&1 & echo $! >uae.pid
for i in $(seq 60); do [ -e w2/conv.done ] && break; sleep 2; done; sleep 3; DISPLAY=:215 import -window root sh/conv.png; bash $W/stop.sh
