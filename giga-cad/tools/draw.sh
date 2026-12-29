# draw.sh TAG : from main menu with Modi set, Darstellen and wait with warp until the picture stops changing
cd $HOME/work/giga-cad; d="python3 scripts/d.py"
$d go:220 wp:8 ky:\\x20 mon:'warp on' >/dev/null; prev=; same=0
for i in $(seq 1 30); do sleep 20; $d s:$1 >/dev/null; h=$(python3 -c "from PIL import Image;import hashlib,sys;print(hashlib.md5(Image.open('shots/$1.png').crop((0,30,720,544)).tobytes()).hexdigest())")
  [ "$h" = "$prev" ] && same=$((same+1)) || same=0; prev=$h; echo $1 $i $same; [ $same -ge 3 ] && break; done
$d mon:'warp off' >/dev/null
