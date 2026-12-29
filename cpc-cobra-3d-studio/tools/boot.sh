# boot.sh: (re)start the emulator with prog.dsk (and optional second disk $B) and wait for the main menu
J=try-cpc-cobra-3d-studio; W=$HOME/tmp/oc-$J; cd $W
D=168; . $W/kit/cpc-drive.sh
if [ -f cap32.pid ] && [ -n "$(cpc_win)" ]; then cpc_focus; cpc_quit; sleep 2; fi
bash $W/kit/cpc-start.sh $J 168 prog.dsk $B; cpc_focus
line 'run"3d' 45
