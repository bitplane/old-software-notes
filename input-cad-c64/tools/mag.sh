# mag.sh ISSUE SPACES : boot that magazine disk, open INPUT-CAD's title page
cd $HOME/work/input-cad-c64; n=$1
bash scripts/drive.sh quit 2>/dev/null
cp unpack/input64-$n.g64 mag-$n.g64
bash scripts/start.sh mag-$n.g64; sleep 5; bash scripts/drive.sh warp w:30 warp w:2
for ((i=0;i<$2;i++)); do bash scripts/drive.sh k:space w:1; done
bash scripts/drive.sh k:Return warp w:40 warp w:3 s:t$n k:Control_L+h w:6 s:h$n-1
