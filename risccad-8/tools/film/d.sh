# d.sh CMD... - drive the running emulator (b.py commands; coordinates are RISC OS pixels from the top left).
. "$(dirname "$0")/env.sh"; cd $W; export N DN=$N MODE=1280x1024
timeout 170 python3 tools/d.py "$@"
