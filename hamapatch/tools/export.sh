# export.sh STEM item-y:file-name ...
. $HOME/work/hamapatch/scripts/lib.sh
for a in "$@"; do y=${a%%:*}; f=${a#*:}
  x "k Escape" "c 14 37" "w 0.7" "m 36 177" "w 1.2" "m 200 177" "w 0.5" "c 200 $y" "w 2" "s d_$f" "c 452 525" "w 1.5" "k End" "k shift+Home" "t C:\\t\\$f" "k Return" "w 2.5" "s x_$f"
done
ls $W/wp/drive_c/t | grep -v hmp
