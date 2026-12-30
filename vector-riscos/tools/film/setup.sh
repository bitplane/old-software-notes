#!/bin/bash
# setup.sh - about 30 s after start.sh: cancel the "no !Boot" box, set the screen mode, start !System and the program.
# MODE=960x540 (in hostfs/mdf,004; exactly half of 1920x1080), APP = the program's path on HostFS
W=${W:-$(cd "$(dirname "$0")/.." && pwd)}; export W; MODE=${MODE:-960x540}; APP=${APP:-Vec.V155.!Vector}
A="python3 $(dirname "$0")/acorn.py"
$A c:336,321 w:4 k:F12 w:2 t:'LoadModeFile HostFS::HostFS.$.mdf' k:Return w:1 t:"WimpMode X${MODE%x*} Y${MODE#*x} C32K" k:Return w:2 k:Return w:4
$A k:F12 w:2 t:'Filer_Run HostFS::HostFS.$.Vec.V155.!System' k:Return w:1 t:"Filer_Run HostFS::HostFS.\$.$APP" k:Return w:3 k:Return w:4 s:setup
