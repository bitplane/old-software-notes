# menu.sh TITLEX ITEMX ITEMY : hover a title, click an item
W=~/tmp/oc-learn-3d-zeichnen-atari; python3 -I $(dirname "$0")/pt.py m:$1,9 w:1.5 c:$2,$3 w:3
