W=$HOME/work/terramodel; x=$W/tools/x; export DISPLAY=:145; S=$W/shots/e3
cl(){ $x "k Escape" "w 1" "c 290 925" "k ctrl+a" "t $1" "k Return" "w ${2:-3}"; }   # type on the command line
sh_(){ import -window root $S/$1.png; }
sheet(){ o=$1; shift; t=(); for n in "$@"; do convert \( $S/$n.png -resize 640x480 \) \( $S/$n.png -crop 1280x120+0+840 +repage -resize 640x \) -append -background white -fill blue -pointsize 22 -gravity northeast -annotate +5+50 "$n" $S/$n.t.png; t+=($S/$n.t.png); done; montage "${t[@]}" -tile 3x -geometry +3+3 $S/$o.png; }
# sel MODE : right-click at (1000,300) and choose from the select-option menu
sel(){ case $1 in Crossing) p="1028 324";; Inside) p="1028 375";; Layer) p="1028 392";; Name) p="1028 426";; Points) p="1028 477";; Record) p="1028 494";; Type) p="1124 324";; Window) p="1124 358";; esac; $x "r 1000 300" "w 2" "c $p" "w 2"; }
ok(){ $x "c 194 922" "w 3"; }
undo(){ $x "c 62 37" "w 1" "c 62 57" "w 3"; }
fld(){ $x "c $1 923" "w 1" "k ctrl+a" "t $2"; }
fname(){ $x "c 200 877" "w 1" "k End" "k shift+Home" "t C:\\d\\$1" "w 1" "k Return"; }
sav(){ $x "k Escape" "w 2" "c 31 37" "w 3" "c 60 108" "w 8"; fname $1; $x "w 6"; }
opn(){ $x "k Escape" "w 2" "c 31 37" "w 3" "c 45 74" "w 8"; fname $1; $x "w 9"; }
mod(){ $x "k Escape" "w 1" "c 300 37" "w 3" "c 300 $1" "w 4"; }
newp(){ $x "k Escape" "w 2" "c 31 37" "w 4" "c 45 57" "w 8" "c 642 513" "w 8"; fname $1; $x "w 9"; }
line(){ cl pl 3; for p in "$@"; do $x "t $p" "k Return" "w 2"; done; $x "k Escape" "w 1"; }
rep(){ $x "k Escape" "w 1" "c 251 37" "w 3" "c 251 $1" "w 4"; }
# grab NAME : copy the open P3Pad report to reports/NAME.txt and close the window
grab(){ sh_ rp_$1; $x "c 600 500" "w 1" "k ctrl+a" "w 2" "k ctrl+c" "w 3"; timeout 10 xclip -selection clipboard -t UTF8_STRING -o > $W/reports/$1.txt; $x "c 946 16" "w 3"; }
