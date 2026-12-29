cd ~/work/a9cad
bash scripts/stop.sh; bash scripts/start.sh; sleep 15; export DISPLAY=:110
for f in wineprefix/drive_c/t/*.dwg; do n=$(basename $f .dwg); case $n in mix) continue;; esac
  bash scripts/x.sh "k Escape" "c 32 38" "w 1" "c 62 79" "w 2" "t C:\\t\\$n.dwg" "k Return" "w 3" "c 332 66" "w 1" "c 332 66" "w 1" "m 900 700" "w 1"
  import -window root -crop 740x571+52+79 +repage shots/pic/$n.png; import -window root shots/full_$n.png
done
cd shots/pic; montage -label %t *.png -geometry 247x190+2+2 -tile 5x ../sheet_pic.png
