W=~/work/autosketch-data
bash $W/sh2/stop.sh
bash $W/sh2/start.sh 28 2>/dev/null
cat > $W/sh2/init.act <<'A'
c 603 547; sleep 3
xdotool windowsize $(xdotool search --name '^AutoSketch' | head -1) 1000 720; sleep 3
A
bash $W/sh2/do.sh init
