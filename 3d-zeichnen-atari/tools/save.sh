# save.sh NAME : DATEIEN > S SAVE, type NAME
W=~/tmp/oc-learn-3d-zeichnen-atari
python3 -I $(dirname "$0")/pt.py m:85,9 w:1.5 c:80,43 w:2.5 t:$1 w:1 k:Return w:3
