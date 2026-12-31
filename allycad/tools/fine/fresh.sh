# in the box: stop our AllyCAD by its id, start it again and log in
W=~/work/allycad; export DISPLAY=:1361
read _ p <$W/scripts/app.pid; kill $p 2>/dev/null; for i in $(seq 20); do kill -0 $p 2>/dev/null || break; sleep .5; done; sleep 1
bash $W/scripts/start.sh
for i in $(seq 60); do xdotool search --name "Enter.*Name" >/dev/null 2>&1 && break; sleep 1; done; sleep 1.5
xdotool key Return; sleep 5
id=$(xdotool search --onlyvisible --name AllyCAD | tail -1); xdotool windowsize $id 1016 736; xdotool windowmove $id 2 20; sleep 1.5
xdotool mousemove 872 155 click 1; sleep 1; import -window root $W/shots/fresh.png
