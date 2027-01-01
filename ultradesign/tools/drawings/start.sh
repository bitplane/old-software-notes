#!/bin/bash
# start.sh draw|convert : display :479 and FS-UAE with UltraDesign (draw) or CADVerter (convert), in the box.
D=479; J=~/work/ultradesign; S=${WORKSHOP:?set WORKSHOP to the workshop folder}; W=$J/amiga
. "$S/shared/tools/hidden-display.sh"
case ${1:-draw} in draw) vol=UD_Disk1 prog=UltraDesign ;; convert) vol=UD_Disk2 prog=CADVerter ;; *) exit 2 ;; esac
printf 'C:SetPatch >NIL:\nLoadWB\nStack 50000\nCD %s:\nRun >NIL: %s\nEndCLI >NIL:\n' $vol $prog > $J/UD_Disk1/s/Startup-Sequence
DISPLAY=:$D xdpyinfo >/dev/null 2>&1 && { echo "display :$D already up"; exit 1; }
setsid Xvfb ":$D" -screen 0 1024x768x24 -nolisten tcp >"$W/xvfb.log" 2>&1 </dev/null & echo $! >"$W/xvfb.pid"
hidden_ready $D || exit 1
cd $S
setsid "$S/tools/sandbox" --display $D "$J" -- env LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=1 SDL_AUDIODRIVER=dummy \
  fs-uae --base_dir="$W/base" --kickstart_file="$S/shared/amiga/KICK31.ROM" --amiga_model=A1200 --fast_memory=8192 \
  --hard_drive_0="$J/UD_Disk1" --hard_drive_0_label=UD_Disk1 --hard_drive_1="$J/UD_Disk2" --hard_drive_1_label=UD_Disk2 \
  --hard_drive_1_priority=-10 --hard_drive_2="$J/Test" --hard_drive_2_label=Test --hard_drive_2_priority=-128 \
  --bsdsocket_library=0 --fullscreen=0 --window_width=960 --window_height=720 --automatic_input_grab=0 \
  --mouse_integration=1 --video_sync=off --volume=0 --floppy_drive_volume=0 >"$W/fs-uae.log" 2>&1 </dev/null &
echo $! >"$W/fsuae.pid"
sleep 20
DISPLAY=:$D import -window root "$W/shots/start.png"
echo up
