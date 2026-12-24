#!/bin/bash
# open.sh NAME - on brett: open the saved part again without saving, so that the cutter's track is gone
cd ~/tmp/surfcam-film; export PATH=$PWD/tools:$PATH DISPLAY=:351
m k:Escape w:.5 k:Escape w:1 k:Escape 'get:c:\work\'$1.dem w:1; ls -la box/pfx/drive_c/work/$1.dem; m shot:reopen
