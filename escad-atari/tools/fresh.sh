# fresh.sh NAME... : restart the program, run batch \NAME (text from $TXT), save as NAME.MOD
cd "${WORKSHOP:?set WORKSHOP to the workshop folder}"; T=programs/escad-atari/new/notes/tools; D=$T/drive.py; S=$HOME/work/escad-atari/run/shots
for n in "$@"; do
  bash $T/stop.sh >/dev/null; bash $T/start.sh
  python3 -I $D w:6 home c:480,280 w:5 'k:;' w:1.2 "t:\\$n" k:Return w:3 ${TXT:+"t:$TXT" k:Return} w:11 m:600,380 s:mk_$n 'k:;' w:1.2 t:sadb k:Return w:3 t:$n k:Return w:4
done
