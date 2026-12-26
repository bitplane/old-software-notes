#!/bin/bash
# tryfile.sh - on the machine with the emulator: loads each try file in a fresh start of the program, takes the screen and the memory line, saves it again as Z-NAME
cd ~/tmp/st-cad-kidron-learn; export PYTHONPATH=tools
for n in "$@"; do WAIT=12 bash tools/re.sh > /dev/null
timeout 90 python3 - $n <<'P'
import sys; from st import *
n=sys.argv[1]; start(); move(20,390); load(n); time.sleep(25 if n[:4]=='MANY' else 1); shot('t-'+n); cmd('memory',.6); shot('m-'+n); key('Return'); time.sleep(.4); cmd('save',.6); cmd('Z'+n,1.5); shot('z-'+n)
P
echo $n; done; echo ALLDONE
