# tools/box bash open.sh PART [SHOT [SHEET]] : load part PART and its sheet (default "sheet") through Set-Up > Drawing (Alt+N),
# fit the sheet (F8), take run/shots/SHOT.png. Works from a fresh start (the parameters box is already up) and from a loaded
# drawing. It looks at the screen to tell which box is up, and stops with a message and a picture if one is not the expected one.
d=$(dirname "$(readlink -f "$0")"); W=${DYNA_WORK:-$HOME/work/dynacadd-atari}; export DISPLAY=:143
sig() { import -window root -crop $1 +repage -depth 8 rgb:- | md5sum | cut -c1-32; }
PARAMS="300x10+170+59"; SELECT="140x12+250+49"          # title bars of the parameters box and of the GEM item selector
ref() { cat $d/sig_$1; }
up() { [ "$(sig ${!2})" = "$(ref $1)" ]; }
fail() { echo "open.sh: $1"; bash $d/d.sh s:open_failed; exit 1; }
bash $d/d.sh home
up params PARAMS || bash $d/d.sh k:Alt_L+n w:3
up params PARAMS || fail "no parameters box"
WARN="28x28+194+163"                                # the stop sign of "Activating a new Part will abort any changes"
bash $d/d.sh c:175,128 w:4
for i in 1 2 3 4; do
  up select SELECT && break
  if up warn WARN; then bash $d/d.sh c:277,249 w:6     # its Ok; the box may then close without opening the selector
  else bash $d/d.sh c:175,128 w:4; fi
done
up select SELECT || fail "no item selector for the part"
bash $d/d.sh k:Escape t:$1 k:Return w:8
up warn WARN && bash $d/d.sh c:277,249 w:6           # the same warning can also come after the part is picked
bash $d/d.sh c:175,160 w:4
up select SELECT || fail "no item selector for the sheet"
bash $d/d.sh k:Escape t:${3:-sheet} k:Return w:8
up params PARAMS || fail "sheet not opened"
bash $d/d.sh c:175,352 w:6 k:F8 w:5 s:${2:-open_$1}
