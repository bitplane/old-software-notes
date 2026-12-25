. ~/tmp/floorplan-3d-film/tools/f.sh
mkdir -p rec; [ -e w/bathroom.bmf ] && { echo "bathroom.bmf is still there"; exit 1; }
N=rec/${TAKE:-t1}; [ -e $N.mkv ] && { echo "$N is there"; exit 1; }
esc; setup; mksheet; M k:Escape; M shot:before; export GLIDE=1 MLOG=$HOME/tmp/floorplan-3d-film/$N.log
ffmpeg -y -loglevel info -thread_queue_size 512 -f x11grab -framerate 30 -video_size 1440x960 -draw_mouse 1 -i :451 -t 600 -c:v libx264rgb -preset ultrafast -threads 6 -qp 0 $N.mkv < /dev/null 2> $N.ff & R=$!
for i in $(seq 200); do grep -q 'Output #0' $N.ff && break; sleep .02; done; echo "$(date +%s.%N) START" >> $MLOG; sleep .6
trap 'kill -INT $R 2>/dev/null; wait $R; ls -la rec' EXIT
for p in a2 a3 b1 b2 c1 c2 d1 d2 d4 d3 e1 e2 e3 e4 f1 f2 g1 g2 g3 g4 g5 g6 h1 h2 h3 i1 i2 j1 k1 k2 k3 k4 k5; do part $p; done
M w:1.5; echo "$(date +%s.%N) END" >> $MLOG; cp w/bathroom.bmf $N.bmf
