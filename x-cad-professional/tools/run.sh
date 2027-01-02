# run.sh DISPLAY : start.sh with the X-CAD drives (run from the workshop folder, in the box)
W=$(cd "$(dirname "$0")" && pwd); x=""
n=2; for i in 2 3 4 5; do x="$x --hard_drive_$n=$W/d$i --hard_drive_${n}_label=XCAD3000-$i"; n=$((n+1)); done
sed 's/--hard_drive_0_label=SYS /--hard_drive_0_label=XCAD3000 /' "$W/start.sh" > "$W/start-x.sh"
bash "$W/start-x.sh" "$1" --ntsc_mode=1 $x
