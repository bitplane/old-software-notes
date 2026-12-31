# r.sh OUT STEP... : rehearse steps, then picture OUT
cd ~/work/minicad-mac-1; export DISPLAY=:397 WORK=$PWD; . scripts/lib.sh; resume
out=$1; shift
timeout ${T:-120} python3 scripts/film.py rehearse "$@" 2>&1 | tail -5
cd shots; L=""; for s in "$@"; do case $s in =*) ;; *) L="$L r_$s.png";; esac; done; montage -tile 2x -geometry +2+2 $L $out.png
cd ..; pause
