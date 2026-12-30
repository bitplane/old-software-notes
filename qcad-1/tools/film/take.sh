# tools/box bash take.sh : fresh QCad, then take.py (REHEARSE=1 for stills only)
W=$(cd "$(dirname "$0")/.." && pwd)
bash $W/tools/stop.sh; sleep 1
rm -f $W/draw/tongs.dxf
timeout 60 bash $W/tools/start.sh
timeout 1500 python3 -I $W/tools/take.py
