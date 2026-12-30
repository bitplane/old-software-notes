# tools/box bash WORK/scripts/start.sh [keep]   fresh disks (unless "keep") and VICE on display 356
D=356; W=$(cd "$(dirname "$0")/.." && pwd); T=~/oldcad-data/tools; cd $W; export LANG=C.UTF-8
[ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & echo $! >xvfb.pid; sleep 1; }
printf '%s\n' '[Version]' ConfigVersion=3.9 '' '[C64SC]' KeySetEnable=1 KeySet1North=65455 KeySet1South=65450 KeySet1West=65453 KeySet1East=65451 KeySet1Fire=65421 >vicerc
mkdir -p cmd out snap; find cmd -type f -delete
[ "$1" = keep ] || { cp disks/boot.d64 disks/boot-run.d64; cp disks/paint.d64 disks/paint-run.d64; }
setsid timeout 3100 $T/sandbox --display $D "$W" -- bash $W/scripts/inner.sh $W >sandbox.log 2>&1 </dev/null &
echo $! >sandbox.pid
for i in $(seq 100); do [ -f cmd/ready ] && break; sleep .3; done; [ -f cmd/ready ] && echo up
