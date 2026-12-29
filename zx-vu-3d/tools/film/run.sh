#!/bin/bash
cd ~/work/zx-vu-3d; rm -rf takes/film; rm -f bell.tzx bellscr.tzx
timeout 1500 python3 take.py > take.log 2>&1
