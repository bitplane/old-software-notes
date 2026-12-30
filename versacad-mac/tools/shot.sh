#!/bin/bash
# shot.sh NAME : screenshot into shots/NAME.png
DISPLAY=:${D:-226} import -window root ~/work/versacad-mac/shots/$1.png
