# sourced inside the box. Settings for work folder and display.
W=${W:-~/work/hamapatch}; N=${N:-278}   # settings; export DISPLAY=:$N
export DISPLAY=:$N
tree(){ echo $1; for c in $(ps -o pid= --ppid $1); do tree $c; done; }
pause(){ [ -f $W/sandbox.pid ] && kill -STOP $(tree $(cat $W/sandbox.pid)) 2>/dev/null; return 0; }
cont(){ [ -f $W/sandbox.pid ] && kill -CONT $(tree $(cat $W/sandbox.pid)) 2>/dev/null; return 0; }
alive(){ [ -f $W/sandbox.pid ] && kill -0 $(cat $W/sandbox.pid) 2>/dev/null; }
