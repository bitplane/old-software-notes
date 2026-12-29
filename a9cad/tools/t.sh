# t.sh tag X Y input... : click a tool, type each input + Return, screenshot the command area after each
cd ~/work/a9cad; tag=$1 x=$2 y=$3; shift 3
if [ $x = M ]; then bash scripts/x.sh "c 130 38" "w 1" "c 150 $y" "w 1" "m 500 400" "s ${tag}_0"; else bash scripts/x.sh "m 400 300" "c $x $y" "w 1" "c $x $y" "w 1" "m 500 400" "s ${tag}_0"; fi
i=0; for a in "$@"; do i=$((i+1)); [ "$a" = RC ] && bash scripts/x.sh "r 700 200" "w 1" "s ${tag}_$i" && continue; bash scripts/x.sh "t $a" "k Return" "w 1" "s ${tag}_$i"; done
cp shots/${tag}_$i.png shots/${tag}_end.png
cd shots; montage -label %t $(for k in $(seq 0 $i); do echo "${tag}_$k.png[700x80+0+668]"; done) -geometry +1+1 -tile 1x ${tag}_cmd.png
