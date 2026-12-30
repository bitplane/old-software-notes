cd ~/work/multicad-atari; rm -f take.avi
timeout 400 python3 -I scripts/film.py -r --only again > rec2.log 2>&1
