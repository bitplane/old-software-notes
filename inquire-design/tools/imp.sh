cd ~/work/inquire-design; x=scripts/x.sh; export DISPLAY=:121
bash $x "k Escape"
for spec in "$@"; do
  IFS=: read i file tag <<<"$spec"
  bash $x "k ctrl+n" "w 1" "k n" "w 2" "c 22 11" "c 36 99" "w 1" "k Down" "k Return" "w 2" "c 547 447" "k Home"
  for j in $(seq 1 $i); do xdotool key Down; sleep .1; done
  bash $x "k Return" "w 1" "c 445 418" "k End" "k shift+Home" "t C:\\t\\$file" "k Return" "w 5" "k alt+v" "k i" "w 2" "s imp_$tag"
  bash $x "k ctrl+a" "w 2" "k End" "k shift+Home" "t C:\\t\\imp_$tag" "k Return" "w 4"
  echo "$tag $(ls wineprefix/drive_c/t/imp_$tag.ipf 2>/dev/null)"
done
