# shutdown.sh : quit nothing yourself first (Cmd-Q in MiniCAD), then Finder Special > Shut Down, then stop our processes
. $HOME/work/minicad-mac-1/scripts/lib.sh
bash $J/scripts/act.sh - hold:231,9 shot:sd s:0.5 m:232,${1:-143} up s:12
resume; P=$(cat $J/emu/b2.pid); for i in $(seq 20); do kill -0 $P 2>/dev/null || break; sleep 0.5; done
kill -0 $P 2>/dev/null && echo "still running" || echo "shut down"
bash $J/scripts/stop.sh
