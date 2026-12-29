# mod.sh NAME KEYS... : load boxclosed from combo3, Modify, press KEYS, save as NAME
W=${W:-$HOME/work/zx-vu-3d}; D=${D:-156}; cd $W; n=$1; shift
bash scripts/load.sh combo4.tzx >/dev/null 2>&1
bash scripts/d.sh k:2 k:Return s:1 s:1 t:boxclosed k:Return s:5 k:1 k:Return s:3 "$@" p:$n-end ${Q-k:q} s:2
d_(){ bash scripts/d.sh "$@"; }; d_ p:$n-menu; bash scripts/save.sh $n; d_ p:$n-after
