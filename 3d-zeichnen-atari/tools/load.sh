# load.sh L|M NAME : DATEIEN > L LOAD (80,27) or M MERGE (80,75)
W=~/tmp/oc-learn-3d-zeichnen-atari; y=27; [ $1 = M ] && y=75
python3 -I $(dirname "$0")/pt.py m:85,9 w:1.5 c:80,$y w:2.5 t:$2 w:1 k:Return w:4
