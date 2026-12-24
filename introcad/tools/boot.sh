#!/bin/bash
# boot.sh [seconds] - on the emulator machine: runs the Amiga in the folder sys/ on hidden display :361, until ./stop is created or the time is up.
# The window is exactly twice the Amiga's picture (752x572 with borders), so every Amiga pixel is a clean 2x2 block. Settings by environment:
#   STATE=N  start from saved memory N instead of booting   WARP=1 fast clock   JIT=1 a very fast processor instead of a plain 68020
# F11, Insert and Home save the machine's memory to slot 1, 2 and 3 in states/; Page Down, End and Page Up bring slot 1, 2 and 3 back
R=$HOME/tmp/drawstudio-re; cd $HOME/tmp/introcad-learn; . ./env.sh; export SDL_AUDIODRIVER=dummy LP_NUM_THREADS=1
[ "${JIT:-1}" = 1 ] && JITON=1; mkdir -p base states shots; rm -f stop
xdpyinfo -display :361 >/dev/null 2>&1 && { echo "display :361 is already in use"; exit 1; }
Xvfb :361 -screen 0 1920x1200x24 & X=$!; hidden_ready 361 || { kill $X; exit 1; }
nice fs-uae --base-dir=$PWD/base --amiga-model=A1200 --kickstart-file=$R/KICK31.ROM --fast-memory=8192 --cpu=68020 ${JITON:+--zorro-iii-memory=65536 --jit-compiler=1 --uae_cachesize=8192 --uae_cpu_speed=max} --hard-drive-0=$PWD/sys --hard-drive-0-label=System --hard-drive-1=$PWD/work --hard-drive-1-label=Work $([ "$NOFLOPPY" ] || echo --floppy-drive-0=$PWD/disk/introcad.adf) --floppy-drive-speed=0 --writable-floppy-images=1 --fullscreen=0 --window-width=1504 --window-height=1144 --stretch=1 --zoom=full --texture-filter=nearest --volume=0 --automatic-input-grab=1 --floppy-drive-0-sounds=off --warp-mode=${WARP:-0} --keyboard-key-f11=action_save_state_1 --keyboard-key-insert=action_save_state_2 --keyboard-key-home=action_save_state_3 --keyboard-key-pagedown=action_restore_state_1 --keyboard-key-end=action_restore_state_2 --keyboard-key-pageup=action_restore_state_3 --save-states-dir=$PWD/states ${STATE:+--load-state=$STATE} $EXTRA > uae.log 2>&1 & U=$!
echo "$X $U" > pids; t=0
while kill -0 $U 2>/dev/null && [ ! -e stop ] && [ $t -lt ${1:-3600} ]; do sleep 1; t=$((t+1)); done
kill -CONT $U; kill $U; sleep 1; kill -9 $U 2>/dev/null; kill $X; echo > pids
