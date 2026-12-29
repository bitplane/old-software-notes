# run inside tools/box: stops only the VICE that start.sh started (killing the sandbox script ends everything in it)
cd ~/work/giga-cad-plus; [ -s vice.pid ] && kill "$(cat vice.pid)" 2>/dev/null; true
