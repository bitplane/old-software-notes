#!/bin/bash
# fresh.sh - a new start as far as the size question
D=~/work/home-plan-dos/scr; bash $D/stop.sh; bash $D/start.sh
python3 -u $D/g.py 'g.type("homepln"); g.key("Return"); s(4); g.key("Escape"); s(1.5); g.key("1"); s(2); g.shot("size"); g.btn(1,1); s(.2); g.btn(1,0); s(1); g.shot("size2")'
