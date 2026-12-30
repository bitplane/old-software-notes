# open.sh INDEX:NAME... - open drawings by their place in the Open list (folders count; 12 rows a page,
# first row y=215, checkbox x=192) and take shots/o_NAME.png. Typing names drops letters: don't.
. "$(dirname "$0")/env.sh"; cd $W; resume
for s in "$@"; do i=${s%:*}; f=${s#*:}; file_ 2 .8
  for k in $(seq 1 $((i/12))); do a c:392,295 w:.3; done
  a c:192,$((215+8*(i%12))) w:.3; [ -n "$SHOW" ] && a s:l_$f; a c:256,335 w:1.2 s:o_$f
done
pause
