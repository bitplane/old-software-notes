W=$(cd "$(dirname "$0")/.." && pwd); cd $W; . ./hidden-display.sh
exec nice dosbox-x -conf $W/pc.conf -set "cpu cycles=fixed ${CYCLES:-40000}" -c "mount c $W/cc" -c "c:" -c "cd PC3D" -c "cls"
