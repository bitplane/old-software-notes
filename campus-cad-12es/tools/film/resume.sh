#!/bin/bash
# resume.sh FROM LAST: goes on in the running session from line FROM with a new take (the old take.avi is written over)
T=$(cd "$(dirname "$0")" && pwd)
{ sed '/^h.ready()/,$d' $T/perform.py; echo "h.rec()"; sed -n "/^say('$1')/,\$p" $T/perform.py; } > $T/part.py
LIMIT=2400 $T/py part $2
