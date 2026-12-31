# boot.sh - in the box: boot afresh, open a blank drawing at 66%, Snap window to the right.
. "$(dirname "$0")/env.sh"; cd $W
bash tools/stop.sh >/dev/null; rm -f "rpc4/hostfs/Work/!Library/Root/CoachWin,020" rpc4/hostfs/D/coach,020 rpc4/hostfs/D/probe,020
bash tools/start.sh >/dev/null
bash tools/d.sh c:1157,994 w:5 g:29,435,1245,80 w:1 c:640,500 w:1 k:F11 w:2 c:786,542 w:1 c:824,648 w:3 m:640,500 s:start
