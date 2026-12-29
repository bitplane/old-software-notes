#!/bin/bash
# shot.sh NAME : the emulator window's contents
. "$(dirname "$0")/env.sh"
import -window root -crop 700x600+160+82 $W/shots/$1.png
