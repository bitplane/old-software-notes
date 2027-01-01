#!/bin/bash
# restart.sh : stop the demo, start it again, click its two start messages away (main window, Woman34.std loaded)
S=~/work/personal-patterns/scripts
bash $S/stop.sh
bash $S/start.sh ${1:-18}
cd $S && python3 -B -c 'from drive import *
click(514,458); click(513,413); time.sleep(1); print(titles())'
