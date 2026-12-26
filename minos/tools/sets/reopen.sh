#!/bin/bash
# reopen NAME... - open each drawing after a restart of the program; pictures r-NAME.png
cd ~/tmp/minos-learn; export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
for n in "$@"; do fresh; m rest:$n w:.6 shot:r-$n; done
nap
