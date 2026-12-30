#!/bin/bash
# setup.sh - in the box, about 30 s after start.sh: cancel the "no !Boot" box, 960x540, a scrap folder, start ProCAD+
W=${W:-$(cd "$(dirname "$0")/.." && pwd)}; export W
A="python3 $(dirname "$0")/acorn.py"
$A c:443,321 w:2 c:336,321 w:4 k:F12 w:3 t:'LoadModeFile HostFS::HostFS.$.mdf' w:1 k:Return w:2 t:"WimpMode X960 Y540 C32K" w:1 k:Return w:2 k:Return w:4
$A k:F12 w:3 t:'Set Wimp$ScrapDir HostFS::HostFS.$.Scrap' w:1 k:Return w:1 t:'Filer_Run HostFS::HostFS.$.CAD.CADdemo.!ProCAD+' w:1 k:Return w:2 k:Return w:8 s:setup
