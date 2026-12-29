# tools/box bash .../start.sh  : (re)start at the Zicon main screen; A = disks/prog.dsk, B = disks/data.dsk
J=try-cpc-amx-3d-zicon; W=$HOME/tmp/oc-$J; cd $W
[ -f cap32.pid ] && kill $(cat cap32.pid) 2>/dev/null; sleep 1
bash $W/kit/cpc-start.sh $J 167 disks/prog.dsk disks/data.dsk
D=167; . $W/kit/cpc-drive.sh; cpc_focus
line 'run"zicon' 25; tap space; sleep 28; joy_on
