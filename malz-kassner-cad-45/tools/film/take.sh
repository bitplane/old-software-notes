# tools/box env REHEARSE=1 bash .../tools/take.sh : a fresh copy of the prefix, start, run take.py
W=$(cd "$(dirname "$0")/.." && pwd)
bash $W/tools/stop.sh app; sleep 2
[ -d $W/wp ] && mv $W/wp $W/wp_$(date +%H%M%S)
cp -a --reflink=auto $W/wp0 $W/wp
bash $W/tools/start.sh; sleep 14
mkdir -p $W/sh
timeout 1500 python3 -I $W/tools/take.py
