#!/bin/sh
# start the version 4 Deluxe demo and click away its two start messages
cd "$(dirname "$0")"
python3 pp.py run "Program Files (x86)/PersonalPatterns/Personal Patterns 4 Deluxe Demo" "PP4 Deluxe Demo.exe"
sleep 10
python3 pp.py click 514 458
sleep 1
python3 pp.py click 513 413
