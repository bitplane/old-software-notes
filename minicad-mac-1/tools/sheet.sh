# sheet.sh OUT COLS SHOT... : contact sheet of screenshots (640x480 each, scaled to 400 wide)
cd $HOME/work/minicad-mac-1/shots; o=$1; c=$2; shift 2; f=(); for s in "$@"; do f+=($s.png); done
montage -label %t -geometry ${G:-400x300+2+2} -depth 8 -tile ${c}x "${f[@]}" $o.png
