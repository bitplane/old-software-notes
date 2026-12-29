# settings for start/stop/x; source me. Run these scripts INSIDE the box: tools/box bash .../start
W=${W:-$HOME/work/malz-kassner-cad-45}   # work folder
SHOP=${SHOP:-~/oldcad-data}
D=${D:-100}                                    # your hidden display number
PREFIX=${PREFIX:-wp}                           # Wine prefix folder inside W (copy of prefix-fresh)
[ -f "$W/local.sh" ] && . "$W/local.sh"        # WINUSER=... if the prefix was made under another account name
WINUSER=${WINUSER:-user}
export DISPLAY=:$D
