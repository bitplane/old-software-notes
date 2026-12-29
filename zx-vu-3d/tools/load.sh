# fresh Fuse with the program loaded; arg: tape (default side A)
W=${W:-$HOME/work/zx-vu-3d}; D=${D:-156}
if [ -f $W/fuse.pid ] && kill -0 $(cat $W/fuse.pid) 2>/dev/null; then $W/scripts/quit.sh; fi
bash $W/scripts/start.sh "$@" >/dev/null
bash $W/scripts/d.sh s:1 k:j c:Control_L+p c:Control_L+p k:Return s:${LOADWAIT:-4}
