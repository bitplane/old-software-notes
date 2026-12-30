W=${W:-$HOME/work/dyoh-arch}; D="python3 -I $W/scripts/drive.py"
export DISPLAY=:228
mpid() { local p a; for p in /proc/[0-9]*; do a=$( { tr "\0" " " <$p/cmdline; } 2>/dev/null ) || continue; case "$a" in "mame "*oc-try-dyoh-arch*) echo ${p#/proc/};; esac; done; }
pause() { local p; for p in $(mpid); do kill -STOP $p; done; }
resume() { local p; for p in $(mpid); do kill -CONT $p; done; }
trap pause EXIT
resume; sleep 2
sheet() { local out=$1; shift; local L=() n; for n in "$@"; do L+=(-label $n $W/shots/$n.png); done; montage -pointsize 14 -tile 2x -geometry 528x396+2+2 "${L[@]}" $W/shots/$out.png; }
menu() { $D "p $1 51" "w 1.5" "r $2 $3" "w ${4:-3}"; }
saveas() { menu 125 150 192 4; $D "t $1" "k Return" "w 8" "s saved-$1"; }
opt() { menu 600 420 $1 ${2:-4}; }
new() { menu 125 150 81 3; $D "c 352 311" "w 3"; }
