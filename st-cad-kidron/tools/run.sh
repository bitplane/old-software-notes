#!/bin/bash
# run.sh SCRIPT.py - runs it with st.py's functions loaded
D=~/work/st-cad-kidron-data; cd $D/k
(echo "import st, os, time; from st import *"; cat pre.py; cat "$1") > go.py; DISPLAY=:201 PYTHONPATH=$D/tools timeout 500 python3 -u go.py
