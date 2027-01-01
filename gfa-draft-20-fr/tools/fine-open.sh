. ~/work/gfa-draft-20-fr/lib.sh   # = fine-lib.sh
# open.sh NAME... : boot once, load each file through the program's own selector, picture
ld(){ $D home r u:103,44 w:1.5 c:357,233 w:1.5 k:Escape t:$1 k:Return w:1 m:560,340; settle 20; }
shots1(){ convert pics/$1.png -colors 4 png8:pics/$1.png; }
boot ZZW$RANDOM
for n in "$@"; do
 case $n in
  *.SYM) new_; sload $n; settle 10; shot _t; cp shots/_t.png pics/$n.png; $D r w:1.5 ;;
  *) ld $n; shot _t; cp shots/_t.png pics/$n.png ;;
 esac
 echo "done $n $(date +%T)"
done
pause
