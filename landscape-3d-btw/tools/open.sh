#!/bin/bash
# open.sh NAME : File > Open NAME.lnd. If "Save changes before opening new file?" comes up it answers No
# (the letter n does no harm otherwise).
"$(dirname "$(readlink -f "$0")")/g.py" key ctrl+o : sleep 3 : key n : sleep 4 : key Home shift+End : type "$1.lnd" : sleep 1 : key Return : sleep 5
