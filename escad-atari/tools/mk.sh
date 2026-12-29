# mk.sh NAME... : F8, run batch \NAME, save as NAME.MOD, one sheet of what was on screen
cd "${WORKSHOP:?set WORKSHOP to the workshop folder}"; D=programs/escad-atari/new/notes/tools/drive.py; S=$HOME/work/escad-atari/run/shots
for n in "$@"; do
  python3 -I $D k:F8 w:1.5 'k:;' w:1.2 "t:\\$n" k:Return w:3 ${TXT:+"t:$TXT" k:Return} w:11 m:600,380 s:mk_$n 'k:;' w:1.2 t:sadb k:Return w:3 t:$n k:Return w:3 s:mks_$n
done
f=(); for n in "$@"; do f+=($S/mk_$n.png $S/mks_$n.png); done
montage -label %t -pointsize 14 "${f[@]}" -tile 2x -geometry 420x262+3+3 $S/_mk.png
