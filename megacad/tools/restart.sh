#!/bin/bash
# restart.sh - (emulator machine) ends the program and starts it again, past the title
cd ~/tmp/megacad-learn; bash tools/stop.sh >/dev/null 2>&1; bash tools/boot.sh; tools/app.sh; sleep 9; tools/m 500,250 w:1.5
