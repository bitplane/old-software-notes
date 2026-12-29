# settings for start/stop/x; source me. Run these scripts INSIDE the box: tools/box timeout 90 bash .../start
W=${W:-$HOME/work/malz-kassner-cad-5}    # work folder
SHOP=${SHOP:-~/oldcad-data}
D=${D:-174}                                    # your hidden display number
PREFIX=${PREFIX:-wp}                           # Wine prefix folder inside W
export DISPLAY=:$D
