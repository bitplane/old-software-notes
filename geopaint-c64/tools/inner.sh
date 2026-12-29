W=$HOME/work/geopaint-c64
[ -d "$W" ] || W=$(cd "$(dirname "$0")/.." && pwd)
python3 -I $W/ex/relay.py >$W/ex/relay.log 2>&1 &
cd $W/pr
exec x64sc "$@"
