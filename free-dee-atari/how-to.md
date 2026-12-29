# Running Free_Dee
    tools/box timeout 90 bash programs/free-dee-atari/new/notes/tools/start.sh   # display :142, C: = ~/work/free-dee-atari/c
    tools/box bash programs/free-dee-atari/new/notes/tools/d.sh home w:1 s:x      # commands: see top of drive.py; shots in run/shots
    tools/box bash programs/free-dee-atari/new/notes/tools/stop.sh all
`p:X,Y,Z` sets the key cursor, `zap` empties the model, `sv:NAME` saves .ASC and .DEE (needs "Editable files" ticked, and the file must not exist:
overwriting was not tried). `W` (work folder) may be set for start.sh.
Traps: a command list or an open alert swallows keys; file selector typing can lose a letter (check names); `+` must be sent as `t:+`;
menus stay down until a click; reach the desk menu by going straight down from its icon.
