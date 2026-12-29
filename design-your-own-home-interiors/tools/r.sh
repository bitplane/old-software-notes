# r.sh NAME < steps : (outside the box) run steps in the box; then a contact sheet of the pictures they made
W="${WORK:?set WORK to the work folder}"; cat > $W/tmp/$1.st
~/oldcad-data/tools/box timeout ${TO:-280} bash $W/scripts/go2.sh $W/tmp/$1.st
n=$(sed -n 's/^s //p' $W/tmp/$1.st); [ -n "$n" ] && bash $W/scripts/view.sh $1 $n; true
