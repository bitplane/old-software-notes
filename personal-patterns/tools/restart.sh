#!/bin/sh
# restart.sh : close the Deluxe demo (answering Yes to quit anyway) and start it again
cd "$(dirname "$0")"
python3 pp.py click 730 200; sleep 1
python3 pp.py click 514 452; sleep 2
if python3 pp.py wins | grep -q "'Personal Patterns' "; then python3 pp.py click 478 417; sleep 2; fi
if python3 pp.py wins | grep -q DELUXE; then echo "still open:"; python3 pp.py wins; exit 1; fi
sleep 1; sh del.sh; sleep 2
