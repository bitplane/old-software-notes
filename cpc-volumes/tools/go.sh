# go.sh: start CPC 464, load VOLUMES from tape, stop at the drawing screen. Extra cap32 options pass through.
W=$HOME/work/cpc-volumes; cd $W
[ -f cap32.pid ] && kill $(cat cap32.pid) 2>/dev/null; sleep 1
bash $W/kit/cpc-start.sh try-cpc-volumes 152 vol.cdt -O system.model=0 -O system.ram_size=64 -a 'run"' -a CAP32_TAPEPLAY "$@"
. $W/env.sh; sleep 100; shot $W/a.png; echo w=$(cpc_win)
