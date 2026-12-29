#!/bin/bash
# start TigerCad, press Continue, close the help window
. ${W:-$HOME/work/tigercad}/tools/lib.sh
bash $W/tools/start.sh; cont; x "c 690 516" "w 5" "s ready1" "c 800 316" "k alt+F4" "w 1" "s ready"; pause
