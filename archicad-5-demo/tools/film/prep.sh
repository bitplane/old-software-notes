W=~/work/archicad-5-demo; export DISPLAY=:367
bash $W/scripts/start.sh
bash $W/scripts/x "c 296 183" "w 3"
id=$(xdotool search --onlyvisible --name '^ArchiCAD' | head -1)
xdotool windowsize $id 1278 692; xdotool windowmove $id 0 0; sleep 3
bash $W/scripts/x "c 984 100" "w 2" "m 700 450" "s prep"
