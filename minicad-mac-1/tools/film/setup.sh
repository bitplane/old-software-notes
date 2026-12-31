# setup.sh : fresh boot disk from the original, more memory for the program, register it, Quit; leaves the Finder (running, not paused)
cd ~/work/minicad-mac-1; export DISPLAY=:397 WORK=$PWD
bash scripts/stop.sh; bash scripts/build.sh >emu/build.log 2>&1; rm -f emu/.basilisk_ii_xpram
WAIT=40 timeout 90 bash scripts/start.sh boot </dev/null
timeout 200 bash scripts/act.sh - c:20,33 s:1 c:10,37 s:1 c:145,468 s:1 c:599,66 cmd:o s:3 t:MiniCAD s:1 cmd:o s:5 c:178,191 s:1 cmd:i s:4 drag:218,320,178,320 t:6000 s:1 cmd:w s:2 cmd:o s:15 c:376,68 t:Miller k:Tab t:Mill k:Tab t:Road k:Tab t:Town k:Tab t:00000 k:Tab t:5550100 s:4 c:315,221 s:30 cmd:q s:12 shot:setup
