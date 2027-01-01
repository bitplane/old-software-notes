cd ~/work/hamapatch/scripts; . ./lib.sh
x "k Escape" "k Escape" "w 0.5" "k Escape"; up; mkdir -p $W/re; : > $W/reopen.log
for n in ${ONLY:-$(cat list.txt)}; do
  newdoc; x "k n" "w 0.5"; openf $n; t=$(xdotool search --name "^$n\\.hmp - hamaPatch" 2>/dev/null | head -1; true)
  case $n in
    light-*) lig;; mat-assigned|everything) obj;; mat-colour) tree3; x "c 935 185" "w 0.7";; mat-finish) tree3; x "c 895 153" "w 0.7";; mat-*) tree3;; *) obj;;
  esac
  redraw
  case $n in move-clamped|move-small) selall; model 172;; esac
  x "s re_$n"
  case $n in move-clamped|move-small) x "k Escape" "w 0.7";; esac
  echo "$n title=${t:-NONE}" >> $W/reopen.log
done
echo DONE >> $W/reopen.log
