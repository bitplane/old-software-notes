# reopen.sh NAME... : for each NAME, restart the program, load NAME.MOD, picture into run/shots/re_NAME.png
cd "${WORKSHOP:?set WORKSHOP to the workshop folder}"; T=programs/escad-atari/new/notes/tools; D=$T/drive.py
for n in "$@"; do
  bash $T/stop.sh >/dev/null; bash $T/start.sh
  python3 -I $D w:6 home c:480,280 w:5 k:F3 w:3 t:$n.MOD k:Return w:10 m:620,390 w:1 s:re_$n
done
bash $T/stop.sh >/dev/null
