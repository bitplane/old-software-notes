# restart.sh [diskA] [diskB] [loader]
W=$HOME/work/cpc-cao-loriciels; cd $W; D=146; . $W/kit/cpc-drive.sh
if kill -0 $(cat cap32.pid) 2>/dev/null; then cpc_focus; cpc_quit; sleep 2; kill $(cat cap32.pid) 2>/dev/null; sleep 1; fi
bash $W/kit/cpc-start.sh try-cpc-cao-loriciels 146 ${1:-disks/A.dsk} ${2:-disks/data.dsk}
sleep 3; cpc_focus; for t in 1 2 3; do line "run\"${3:-caocolor}" 30; shot shots/start.png
  c=$(convert shots/start.png -format "%[hex:p{100,100}]" info:); case $c in 000000*) break;; esac; done   # BASIC screen is blue: a key was lost
