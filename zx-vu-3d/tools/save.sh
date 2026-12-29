# at main menu: save the model as $1 to out/$1.tzx
W=${W:-$HOME/work/zx-vu-3d}; D=${D:-156}
bash $W/scripts/d.sh k:F1 k:e k:t k:c s:0.5 k:5 k:Return s:0.5 t:$1 k:Return s:1.5 k:a s:5 k:F6 s:1 k:Tab t:$1.tzx k:Return s:1.5
[ -f $W/$1.tzx ] && mv $W/$1.tzx $W/out/$1.tzx
ls -l $W/out/$1.tzx
