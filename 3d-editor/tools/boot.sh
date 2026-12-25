#!/bin/bash
# boot.sh - makes my copy of RISC OS open the Drawings folder and start 3D Editor by itself, in 1024 by 768
cd ~/tmp/3d-editor-learn/work/rpc/hostfs || exit 1
printf 'WimpMode X1024 Y768 C16M\nFiler_OpenDir HostFS::HostFS.$.Drawings 1300 1400 700 700\nFiler_OpenDir HostFS::HostFS.$.Base 1500 500 300 200\nFiler_Boot HostFS::HostFS.$.CAD.!3DEditor\nFiler_Run HostFS::HostFS.$.CAD.!3DEditor\n' > '!Boot/Choices/Boot/Tasks/Start3D,feb'
