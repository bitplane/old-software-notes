#!/bin/bash
# mk.sh NAME 'drv actions for drawing'  -> new plan, draw, screenshot d_NAME, save NAME.pln
D=$HOME/work/home-plan-dos/scr/drv.sh
R="k:KP_6 k:KP_6 k:KP_6 k:KP_6"
new(){ bash $D k:alt+n s:1 k:a s:1 k:Return s:1.5 k:KP_Multiply s:0.5; }
save(){ bash $D shot:d_$1 k:alt+s s:1.2 del:x t:$1 s:1.5; }
