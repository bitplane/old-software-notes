# usage (in the box): step.sh STEP... ; resumes MAME, runs drive.py steps, pauses MAME again
W=${W:-$HOME/work/animasia-3d}
pids(){ ps -e -o pid=,ppid= | awk -v r="$(cat $W/cfg/mame.pid 2>/dev/null)" '{p[$1]=$2} END{for(i in p){j=i; while(j>1){if(j==r){print i; break}; j=p[j]}}}'; }
for p in $(pids); do kill -CONT $p; done
trap 'for p in $(pids); do kill -STOP $p; done' EXIT
[ $# -gt 0 ] && python3 -I $W/scripts/drive.py "$@"
