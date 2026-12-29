#!/bin/bash
# start.sh [state]  (run in the box from the workshop folder)
S=~/oldcad-data; W=~/work/introcad-data; D=215
cd $W; . $S/shared/tools/hidden-display.sh; mkdir -p base s2 w2 shots sh home
xdpyinfo -display :$D >/dev/null 2>&1 && { echo "display busy"; exit 1; }
setsid Xvfb :$D -screen 0 1920x1200x24 -nolisten tcp >xvfb.log 2>&1 & echo $! >xvfb.pid; hidden_ready $D || exit 1
setsid $S/tools/sandbox --display $D $W -- env LIBGL_ALWAYS_SOFTWARE=1 SDL_AUDIODRIVER=dummy fs-uae --base_dir=$W/base --amiga_model=A1200 --kickstart_file=$S/shared/amiga/KICK31.ROM --fast_memory=8192 --floppy_drive_0=$W/disk/introcad.adf --floppy_drive_speed=0 --writable_floppy_images=1 --hard_drive_1=$W/w2 --hard_drive_1_label=Work --fullscreen=0 --window_width=1504 --window_height=1144 --stretch=1 --zoom=full --texture_filter=nearest --volume=0 --automatic_input_grab=1 --floppy_drive_0_sounds=off --keyboard_key_f11=action_save_state_1 --keyboard_key_pagedown=action_restore_state_1 --save_states_dir=$W/s2 ${1:+--load_state=$1} >uae.log 2>&1 &
echo $! >uae.pid
