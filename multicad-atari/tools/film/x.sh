# x.sh "c X Y" "r X Y" "m X Y" "k KEY" "t TEXT" "s NAME" "w SEC" ...   quick poking, in the box
cd ~/work/multicad-atari; exec timeout 110 python3 scripts/poke.py "$@"
