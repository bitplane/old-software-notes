#!/bin/bash
# start, close About, move the toolbox to the right (positions in how-to.md assume this)
d=$(dirname "$0"); bash $d/start.sh; sleep 8; bash $d/x.sh 'click 415 349' 'sleep 1' 'drag 636 228 900 228' 'sleep 1'
