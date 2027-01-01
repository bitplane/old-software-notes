# r.sh NAME < steps : (outside the box) run steps in the box; then a contact sheet of the pictures they made
W=~/work/dyoh-int; cat > $W/tmp/$1.st
${WORKSHOP:?workshop folder}/tools/box timeout ${TO:-280} bash $W/scripts/go2.sh $W/tmp/$1.st
n=$(sed -n 's/^s //p' $W/tmp/$1.st); [ -n "$n" ] && bash $W/scripts/view.sh $1 $n; true
