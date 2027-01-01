# cp.sh BATCH... : copy originals and pictures of those batches into new/testdata/fine
W=~/work/jil2d; F=${SHOP:?}/programs/jil2d/new/testdata/fine
mkdir -p $F/pictures
for b in "$@"; do for p in $W/keep/$b/*.DWG; do n=$(basename $p .DWG); [ $n = DIMTXT ] && continue; cp $W/keep/$b/$n.DWG $W/keep/$b/$n.FIG $F/; cp $W/pics/$n.png $F/pictures/; done; done
echo "$(ls $F/*.DWG | wc -l) drawings in fine"
