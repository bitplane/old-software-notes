# make.sh NAME : fresh program, Create, run draw/NAME, save out/NAME.tzx
W=${W:-$HOME/work/zx-vu-3d}; D=${D:-156}; cd $W
bash scripts/load.sh >/dev/null; bash scripts/d.sh k:1 k:Return s:3
source draw/$1
bash scripts/d.sh p:$1-end k:q s:2
bash scripts/save.sh $1
bash scripts/d.sh p:$1-saved
