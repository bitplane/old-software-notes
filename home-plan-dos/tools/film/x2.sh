#!/bin/bash
exec ~/oldcad-data/tools/box timeout ${T:-500} python3 -u ~/work/home-plan-dos/scr/take.py "$@"
