# usage (in the box): saveas.sh name ; File > Save As, type a lower-case name key by key, save, screenshot shots/save-name.png
W=${W:-$HOME/work/animasia-3d}
keys=(); for ((i=0;i<${#1};i++)); do keys+=("k ${1:$i:1}"); done
bash $W/scripts/step.sh "p 90 52" "w 4" "m 130 189" "w 3" "r 130 189" "w 15" "${keys[@]}" "w 2" "k Return" fast "w 30" slow "w 3" "s save-$1"
