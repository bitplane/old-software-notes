# run.sh LIST [NAME...]: each line "name | words for bc.py". Empties the drawing, runs the words, saves BDF, DXF, PCX to C:\D
W=~/work/bcad; cd $W; export DISPLAY=:554; P=$WORKSHOP/tools/pause; $P -r oc-data-bcad >/dev/null 2>&1
L=$1; shift
while IFS='|' read -r n w; do n=$(echo $n); [[ $n == \#* || -z $n ]] && continue; [ $# -gt 0 ] && [[ " $* " != *" $n "* ]] && continue
  eval "a=($w)"
  timeout ${T:-170} python3 -B my/bc.py Q "${a[@]}" w:.3 E E s:$n "S:c:\\d\\$n" "D:c:\\d\\$n" "X:c:\\d\\$n" || echo "$n FAILED"
  python3 -B -c "import sys; sys.path.insert(0,'my'); import bc; sys.exit(0 if bc.where() else 1)" || { echo "$n: no arrow, stopping"; break; }
  echo "$n $(ls -l c/D | awk -v N=${n^^} '$9 ~ "^"N"\\." {printf "%s %s  ",$9,$5}')"
done < $L
$P oc-data-bcad >/dev/null 2>&1; echo done
