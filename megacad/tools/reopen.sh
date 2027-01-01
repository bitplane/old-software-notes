#!/bin/bash
# (in the box) restart, open every drawing again, picture of each; log in reopen.log
cd ~/work/megacad/fine; timeout 60 bash restart.sh
names=$(cd ../box/pfx2/drive_c/F && ls *.PRT | grep -v '^T1\.' | sed 's/\.PRT$//')
T=900 bash go.sh reopen.py $names FLAG.MAC PAIR.MAC > reopen.log 2>&1
