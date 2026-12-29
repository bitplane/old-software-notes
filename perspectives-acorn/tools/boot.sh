#!/bin/bash
# boot.sh - after start.sh: get past the boot message, 800x600, open the demo's folder.
cd $HOME/tmp/oc-learn-perspectives-acorn
python3 tools/a.py w:8 c:336,343 w:4 k:F12 w:2 "t:LoadModeFile HostFS::HostFS.\$.mdf" k:Return w:1 "t:WimpMode X1024 Y768 C256" k:Return w:2 k:Return w:3 \
 k:F12 w:2 "t:Filer_OpenDir HostFS::HostFS.\$.Perspect 20 720 460 260" k:Return w:1 k:Return w:3 s:${1:-desk}
