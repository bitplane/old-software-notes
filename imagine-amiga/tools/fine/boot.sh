# boot.sh : stop my emulator and start a fresh one in the Detail editor (run outside the box)
J=~/work/NAME      # run from the workshop folder
tools/pause -r oc-NAME >/dev/null
tools/box timeout 30 bash $J/amiga/stop.sh
tools/box timeout 60 bash $J/amiga/start.sh 493 --uae_fpu_model=68882 --ntsc_mode=1 | tail -1
tools/box timeout 100 python3 -B -I $J/amiga/drive.py 493 sleep:10 500,300,1 sleep:8 amiga:2 sleep:12 shot:boot
tools/pause oc-NAME >/dev/null
