#!/bin/bash
# set16 - loose faces from IGES made into a solid again
cd ~/tmp/minos-learn; export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
fresh; m rest:iges-in-cut w:1 f:TOP w:.5 f:PAST w:.4 T:-20,0 w:.4 shot:zg0 k:Return w:.5 shot:zg1 k:Return w:.5 shot:zg2 z saveall:iges-in-cut-solid; nap
