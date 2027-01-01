source $W/scripts/g.sh
colour 72 236; style 342
# txt ALIGN_Y DIR_Y : open text tool with alignment 388 centre / 408 right of cursor, 464 horizontal / 484 vertical
txt(){ TOOL 164; c 448 $1; c 470 $2; c 432 532; mv_ 420 350; }
put(){ txt $1 $2; c 400 350; sleep 0.3; t "$3"; k Return; sleep 0.5; [ $1 = 408 ] && k Return; k Escape; }
# pick font size/weight/colour in Tools > Textsize
# fnt NAME STYLE SIZE : Tools > Textsize box, typing into its three fields
fld(){ xdotool mousemove $1 170; sleep 0.2; xdotool click --repeat 2 --delay 80 1; sleep 0.3; k ctrl+a; t "$2"; }
fnt(){ TOOL 242; sleep 0.5; fld 90 "$1"; fld 225 "$2"; fld 305 "$3"; shot fnt; c 385 160; }
