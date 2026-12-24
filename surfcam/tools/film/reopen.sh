#!/bin/bash
# reopen.sh NAME - on brett: stop the cutter, save the part as c:\work\NAME and open it again, so that the cutter's track is gone
cd ~/tmp/surfcam-film; export PATH=$PWD/tools:$PATH DISPLAY=:351
m k:Escape w:.5 k:Escape w:1 k:Escape save:$1 w:1 'get:c:\work\'$1.dem w:1; ls -la box/pfx/drive_c/work/$1.dem; m shot:reopen
