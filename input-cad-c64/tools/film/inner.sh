# inside the sandbox: monitor relay, then VICE
W=$(cd "$(dirname "$0")/.." && pwd)
python3 -I $W/scripts/relay.py >$W/scripts/relay.log 2>&1 &
cd $W
exec x64sc "$@"
