. ~/work/madori/scripts/lib.sh
FINE=${WORKSHOP:?}/programs/madori/new/testdata/fine
if [ "$1" = resave ]; then
  for a in 1 2 3; do reopen room-base; sav resaved "3-mat room"; [ -f $F/RESAVED.MDW ] && break; done; show resaved; cp $F/RESAVED.MDW $FINE/resaved.mdw
  shift
fi
for n in $FINE/*.mdw; do n=$(basename $n .mdw)
  [ -f $FINE/pictures/$n.png ] && continue
  ok=; for a in 1 2 3; do r=$(reopen $n); echo "$r"; case $r in *OPENED*) ok=1; break;; esac; done
  [ -n "$ok" ] && convert $W/shots/op_$n.png -crop 667x533+0+0 +repage -colors $([[ $n == *photos* || $n == everything ]] && echo 192 || echo 48) PNG8:$FINE/pictures/$n.png
done
stop; echo END
