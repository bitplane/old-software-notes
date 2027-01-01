# boot.sh: start cap32 (printer on) with prog.dsk, run"3d with the speed limit off while loading
J=data-cpc-cobra-3d-studio; W=~/work/$J; cd $W; D=445; . $W/kit/cpc-drive.sh
[ -f cap32.pid ] && kill -CONT $(cat cap32.pid) 2>/dev/null && { kill $(cat cap32.pid); sleep 1; }
bash $W/kit/cpc-start.sh $J 445 prog.dsk -O system.printer=1; cpc_focus
line 'run"3d' 50; shot $W/shots/boot.png
