# source inside the box. Display 497, folder oc-data-madori
W=~/work/madori; export DISPLAY=:497 LANG=ja_JP.UTF-8 LC_ALL=ja_JP.UTF-8
D=$W/wp/drive_c; F=$D/f; mkdir -p $F $W/shots
startx(){ [ -S /tmp/.X11-unix/X497 ] && return; setsid Xvfb :497 -screen 0 1024x768x24 -nolisten tcp >$W/xvfb.log 2>&1 & echo $! > $W/xvfb.pid; sleep 1.5; }
stop(){ local p=$(cat $W/wine.pid 2>/dev/null); [ -n "$p" ] && ps -o args= -p $p | grep -q oc-data-madori && kill $p; for i in $(seq 30); do ps -p ${p:-999999} >/dev/null 2>&1 || break; sleep 0.3; done; rm -f $W/wine.pid; sleep 1; }
stopx(){ local p=$(cat $W/xvfb.pid 2>/dev/null); [ -n "$p" ] && ps -o args= -p $p | grep -q ':497' && kill $p; rm -f $W/xvfb.pid; }
names(){ for i in $(xdotool search --onlyvisible --name . 2>/dev/null); do xdotool getwindowname $i 2>/dev/null; done; }
isvis(){ names | grep -qF -- "$1"; }
start(){ startx; stop; cd $W; setsid "${WORKSHOP:?}"/tools/sandbox --display 497 $W -- env -i HOME=$W/home USER=user DISPLAY=:497 LANG=ja_JP.UTF-8 LC_ALL=ja_JP.UTF-8 WINEPREFIX=$W/wp WINEDEBUG=-all WINEDLLOVERRIDES="winebrowser.exe,winemenubuilder.exe=d" PATH=/opt/wine-stable/bin:/usr/bin:/bin bash -c 'cd wp/drive_c/madori && wine mdrwin.exe; wineserver -w' >$W/wine.log 2>&1 & echo $! > $W/wine.pid
  for i in $(seq 100); do sleep 0.3; isvis まどりWindows && break; done; sleep 2; }
mv_(){ xdotool mousemove $(($1-3)) $(($2-3)); sleep 0.08; xdotool mousemove $1 $2; sleep 0.15; }
c(){ mv_ $1 $2; xdotool mousedown 1; sleep 0.12; xdotool mouseup 1; sleep ${3:-0.4}; }
rc(){ mv_ $1 $2; xdotool mousedown 3; sleep 0.12; xdotool mouseup 3; sleep ${3:-0.5}; }
k(){ xdotool key --delay 100 "$@"; sleep 0.3; }
t(){ xdotool type --delay 60 -- "$1"; sleep 0.4; }
shot(){ import -window root $W/shots/$1.png; }
notice(){ if isvis お知らせ; then c 129 250 1; fi; }
tree(){ local p=$1; echo $p; for ch in $(ps -o pid= --ppid $p); do tree $ch; done; }
freeze(){ local p=$(cat $W/wine.pid 2>/dev/null); [ -n "$p" ] && kill -STOP $(tree $p) 2>/dev/null; }
thaw(){ local p=$(cat $W/wine.pid 2>/dev/null); [ -n "$p" ] && kill -CONT $(tree $p) 2>/dev/null; }
WA="91 102"; YO="91 134"; GE="91 71"; RO="91 166"; KA="211 72"; MD="211 103"; SH="211 134"; TO="331 72"; KI="331 103"; BA="331 135"; GA="450 74"; SO="450 134"; PH="450 164"
UP="243 233"; LE="219 255"; RI="267 255"; DN="243 274"
# pick "CATX CATY" INDEX : category and list item (10 rows visible, then scroll)
label(){ c 263 409 0.4; k End; k shift+Home; if [ -n "$1" ]; then t "$1"; else k Delete; fi; }
ok(){ c 243 308 1; }
put(){ mv_ 600 500; sleep 0.2; mv_ $1 $2; sleep 0.25; c $1 $2 1; }
# add "CAT" INDEX X Y : one part, upright, its own note
add(){ selopen || return 1; pick "$1" $2; ok; put $3 $4; }
sav(){ local j; for j in 1 2 3; do notice; c 73 61 1.5; notice; waitvis ファイル保存 10 && break; c 400 450 0.5; done
  c 213 131 0.6; k End; k shift+Home; t "C:\\f\\$1.MDW"; c 250 292 0.5; if [ -n "$2" ]; then t "$2"; fi; c 262 320 2; notice; }
show(){ local u=${1^^}; if [ -f $F/$u.MDW ]; then echo "== $1: $(head -1 $F/$u.MDW | iconv -f cp932 -t utf-8 | tr -d '\r') | $(sed 1,10d $F/$u.MDW | iconv -f cp932 -t utf-8 | tr -d '\r' | grep -vE '^ [0-9]+ ,, 20000 , 20000 ,,$' | tr '\n' '~' | sed 's/ , /,/g; s/~/ ~ /g' | head -c 700)"; else echo "NOT SAVED $1"; fi; }
# run NAME "comment" steps-function : fresh program, place, save, picture of the plan before saving
# reopen NAME : fresh program, the file alone in C:\, open it, wait for the title, picture in shots/op_NAME.png
reopen(){ local u=${1^^}; stop; for f in $D/*.MDW; do [ -e "$f" ] && mv "$f" $W/out/last-opened.MDW; done; cp $F/$u.MDW $D/$u.MDW || return 1
  start; sleep 4; c 48 61 1; waitvis お知らせ 30; sleep 1.5; c 129 250 1; waitvis 読み込み 30 || { echo "NO DIALOG $1"; return 1; }; sleep 1.5; c 150 132 1.5; c 262 312 1
  for i in $(seq 240); do names | grep -qiF "$u.MDW" && break; isvis お知らせ && c 129 250 1; sleep 0.5; done
  sleep 2; for i in 1 2 3; do isvis お知らせ && c 129 250 1; done; sleep 1
  local prev=; for i in $(seq 90); do shot op_$1; local h=$(convert $W/shots/op_$1.png -crop 660x480+3+47 -format '%#' info:); [ "$h" = "$prev" ] && break; prev=$h; sleep 2; done
  local tt=$(names | grep -iF "$u.MDW" | head -1); if [ -n "$tt" ]; then echo "OPENED $1 | $tt"; else echo "NOT OPEN $1"; fi; }
sx(){ echo $(( ($1+7)/15+3 )); }; sy(){ echo $(( ($1+7)/15+47 )); }
# part CAT INDEX X_twips Y_twips [NOTE] [ROTbutton]   NOTE "-" = leave the part's own note, "" = emptied
selopen(){ c 216 61 0.8; waitvis セレクタ 15 && return 0; isvis お知らせ && c 129 250 1; c 216 61 0.8; waitvis セレクタ 12 && return 0; echo "no selector"; FAILED=1; return 1; }
part(){ [ -n "$FAILED" ] && return 1; selopen || return 1; pick "$1" $2; [ -n "$6" ] && { eval "c \$$6 0.8"; }; [ "${5--}" != "-" ] && label "$5"; ok; put $(sx $3) $(sy $4); }
# run NAME "comment" steps : fresh program, place, save; the whole drawing is tried again if a dialog did not come
run(){ local u=${1^^} a; [ -f $F/$u.MDW ] && mv $F/$u.MDW $W/out/$u.prev
  for a in 1 2 3 4; do FAILED=; start; sleep 3; $3; [ -n "$FAILED" ] && continue; local x=$(extra); [ -n "$x" ] && { echo "stray dialog: $x"; continue; }; names | grep -q "c:" && { echo "a file got opened"; continue; }; shot pl_$1; sav $1 "$2"; [ -f $F/$u.MDW ] && break; shot fail_$1; done; show $1; }
GX=(300 2800 5300 7800); GY=(1000 3600 6200)
PX=(300 3700 7100); PY=(1000 3700 6400)
# grid CAT first last : list items first..last in cells, 4 across
grid(){ local n=0 i; for i in $(seq $2 $3); do part "$1" $i ${GX[$((n%4))]} ${GY[$((n/4))]} || return 1; n=$((n+1)); done; }
pgrid(){ local n=0 i; for i in $(seq $1 $2); do part "$PH" $i ${PX[$((n%3))]} ${PY[$((n/3))]} || return 1; n=$((n+1)); done; }
save_fine(){ local n; for n in "$@"; do cp $F/${n^^}.MDW "${WORKSHOP:?}"/programs/madori/new/testdata/fine/$n.mdw; done; }
waitvis(){ local w; for w in $(seq ${2:-40}); do isvis "$1" && return 0; sleep 0.3; done; return 1; }
# list items below the tenth are reached with the Down key (scroll-arrow clicks sometimes opened other dialogs)
pick(){ c $1 0.8; if [ $2 -gt 9 ]; then c 350 217 0.8; xdotool key --repeat $2 --delay 200 Down; sleep 1; else c 350 $((217+18*$2)) 1; fi; }
extra(){ names | grep -vE '^(MDRWIN|まどりWindows.*)$' | head -3 | tr '\n' ' '; }
