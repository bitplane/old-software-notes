#!/bin/bash
exec $WORKSHOP/tools/box env DISPLAY=:340 timeout 1500 python3 ~/work/allycad/scripts/take.py "$@"
