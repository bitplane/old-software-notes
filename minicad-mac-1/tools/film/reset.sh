# reset.sh : quit the program, shut the Mac down, remove the rehearsal drawing, start again with an empty Untitled
J=~/work/minicad-mac-1; cd $J
timeout 60 bash scripts/act.sh - menu:52,9,75,255 s:8 shot:q
timeout 60 bash scripts/shutdown.sh
hmount emu/boot.dsk >/dev/null; hdel ':MiniCAD:mill wheel'; hls ':MiniCAD'; humount >/dev/null
export DISPLAY=:397; WAIT=40 timeout 80 bash scripts/start.sh boot </dev/null
