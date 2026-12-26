#!/bin/bash
# set20 - unit back to millimetres, a centimetre file opened there
cd ~/tmp/minos-learn; export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
fresh; m z f:FILE w:.5 82,152 w:.8 1000,300 w:.6; for i in 1 2 3 4 5 6 7 8; do m row:7 w:.4 shot:zk$i; done
