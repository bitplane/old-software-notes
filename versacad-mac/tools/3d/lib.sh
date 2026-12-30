# common: J, DISPLAY, the emulator's own process ids
J=$HOME/work/versacad-mac-3d; export DISPLAY=:254; cd $J
tree() { local c; for c in $(ps -o pid= --ppid $1); do tree $c; done; echo $1; }
emupids() { tree $(cat emu/b2.pid); }
emu_stop() { kill -STOP $(emupids) 2>/dev/null; }
emu_cont() { kill -CONT $(emupids) 2>/dev/null; }
