cd ~/work/a9cad
i=0; for x in 32 62 94 130 170 217 259; do i=$((i+1)); bash scripts/x.sh "c $x 38" "w 1" "s menu$i" "k Escape" "k Escape"; done
# submenus
bash scripts/x.sh "c 130 38" "w 1" "k Up" "k Up" "k Up" "k Up" "w 1" "k Right" "w 1" "s menu_dim" "k Escape" "k Escape" "k Escape"
bash scripts/x.sh "c 94 38" "w 1" "k Down" "k Down" "k Down" "k Down" "k Right" "w 1" "s menu_zoom" "k Escape" "k Escape" "k Escape"
cd shots; montage -label %f menu*.png -crop 0x0 -geometry 512x384+2+2 -tile 3x menusheet.png
