#!/bin/bash
# setup.sh - after start.sh and ~30 s: dismiss the boot message, set the mode, start !System and !Vector, open InfoFiles
cd $HOME/tmp/oc-learn-vector-riscos; export WORK=$PWD DN=188; A="python3 tools/a.py"
$A c:336,343 w:4 k:F12 w:2 t:'LoadModeFile HostFS::HostFS.$.mdf' k:Return w:1 t:'WimpMode X1024 Y768 C32K' k:Return w:2 k:Return w:4
$A k:F12 w:2 t:'Filer_Run HostFS::HostFS.$.Vec.V155.!System' k:Return w:1 t:"Filer_Run HostFS::HostFS.\$.Vec.${APP:-V155.!Vector}" k:Return w:4 t:'Filer_OpenDir HostFS::HostFS.$.Vec.V155.InfoFiles 560 80 440 300' k:Return w:2 k:Return w:3 s:setup
