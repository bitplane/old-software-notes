#!/bin/bash
# x 'code' : run python with g in the box
exec ~/oldcad-data/tools/box timeout ${T:-120} python3 -u ~/work/home-plan-dos/scr/g.py "$1"
