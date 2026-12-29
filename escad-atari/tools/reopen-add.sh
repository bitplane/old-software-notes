# reopen-add.sh NAME... : for drawings that hang LADEN (no width or no height): restart, load SQUARE.MOD,
# add NAME.MOD with HINZULADEN (Esc first: the selector keeps the last name), zoom out, picture run/shots/add_NAME.png
cd "${WORKSHOP:?set WORKSHOP to the workshop folder}"; T=programs/escad-atari/new/notes/tools; D=$T/drive.py
for n in "$@"; do
  bash $T/stop.sh >/dev/null; bash $T/start.sh
  python3 -I $D w:6 home c:480,280 w:5 k:F3 w:3 t:SQUARE.MOD k:Return w:10 m:67,8 w:1 c:103,43 w:3 k:Escape t:$n.MOD k:Return w:10 'k:;' w:1.2 t:zomo k:Return w:6 m:620,390 w:1 s:add_$n
done
bash $T/stop.sh >/dev/null
