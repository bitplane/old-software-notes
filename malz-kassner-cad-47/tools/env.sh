# settings for start/stop/x; source me. Run these scripts INSIDE the box: tools/box bash .../start
W=${W:-~/work/malz-kassner-cad-47}   # work folder
SHOP=${SHOP:-$(cd "$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")/../../../../.." && pwd)}   # the workshop
D=${D:-570}                                    # your hidden display number
PREFIX=${PREFIX:-wp}                           # Wine prefix folder inside W (copy of prefix-fresh)
[ -f "$W/local.sh" ] && . "$W/local.sh"        # WINUSER=... if the prefix was made under another account name
WINUSER=${WINUSER:-user}
export DISPLAY=:$D
