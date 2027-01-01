#!/bin/bash
# reopen every file after a restart, 12 to a start
cd ~/work/pv-elite; mapfile -t N < names.txt; : > refall.log
for ((i=0;i<${#N[@]};i+=12)); do
  { echo 'begin(); k("Alt_L+c"); time.sleep(.5)'; for n in "${N[@]:i:12}"; do echo "reopen('$n')"; done; } > run/ref.py
  T=580 ./batch.sh run/ref.py >> refall.log 2>&1
done
echo ALLDONE >> refall.log
