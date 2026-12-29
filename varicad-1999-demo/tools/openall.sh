# open each draw\NAME.dwb in the running program, view = sheet format, screenshot $J/op/NAME.png
# usage: openall.sh FIRST NAME...   FIRST=1 if the Open dialog is already up and shows C:\VariCAD\draw\ , else 0.
# The Open dialog is centred on the mouse (hence the move to 567,407 first; OK is then at 518,703).
. "$(dirname "$0")/env.sh"; X="$(dirname "$0")/x.sh"; mkdir -p $J/op; first=$1; shift
for b in "$@"; do
  [ $first = 1 ] && first=0 || bash $X 'm 567 407' 'y vyv'
  bash $X "t $b.dwb" 'c 518 703' 'y zfo' 'm 870 710' 's op/'$b
done
