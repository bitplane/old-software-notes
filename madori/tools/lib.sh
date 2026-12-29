W=$HOME/tmp/oc-learn-madori; export DISPLAY=:198 LANG=ja_JP.UTF-8 LC_ALL=ja_JP.UTF-8; cd $W/shots
u(){ bash $W/scripts/go.sh "$1" "$2" >/dev/null; }
vis(){ for i in $(xdotool search --name . ); do xwininfo -id $i | grep -q IsViewable && echo -n "[$(xdotool getwindowname $i)] "; done; echo; }
alive(){ ps -eo args | grep -q '^C:.*mdrwin' && echo -n "alive " || echo -n "DEAD "; vis; }
notice(){ for i in $(xdotool search --name 'お知らせ'); do if xwininfo -id $i | grep -q IsViewable; then u n "c 129 250;s 1"; fi; done; }
# part "CATX CATY" INDEX X Y [extra actions before 決定]
part(){ u p "c 216 61;s 2;c $1;s 1;c 350 $((213+18*$2));s 1;${5:-s 0};c 243 308;s 1;m 300 400;s 1;m $3 $4;s 1;c $3 $4;s 2"; }
# sav NAME "comment"
sav(){ notice; u s "c 73 61;s 3"; notice; u s "c 213 131;s 1;k End;k shift+Home;t C:\\P\\$1.MDW;c 250 292;s 1;t $2;s 1;c 262 320;s 3"; import -window root sv_$1.png; notice; ls $W/wp/drive_c/p/$1.MDW >/dev/null 2>&1 && { echo "== $1"; iconv -f cp932 -t utf-8 $W/wp/drive_c/p/$1.MDW | tr -d '\r' | grep -vE '^ [0-9]+ ,, 20000 , 20000 ,,$' | tr '\n' '|'; echo; } || { echo "NOT SAVED $1"; alive; }; }
undo(){ notice; u z "c 160 61;s 2"; shot undoask; u z "c 148 160;s 2"; }
shot(){ import -window root $1.png; }
WA="91 102"; YO="91 134"; RO="91 166"; KA="211 72"; MD="211 103"; SH="211 134"; TO="331 72"; KI="331 103"; BA="331 135"; GA="450 74"; SO="450 134"; PH="450 164"
fresh(){ bash $W/scripts/restart.sh 9; }
show(){ [ -f $W/wp/drive_c/p/$1.MDW ] && { echo "== $1"; iconv -f cp932 -t utf-8 $W/wp/drive_c/p/$1.MDW | tr -d '\r' | grep -vE '^ [0-9]+ ,, (20000 , 20000|0 , 0) ,,$' | tr '\n' '|'; echo; } || echo "NOT SAVED $1"; }
sav(){ u s "c 73 61;s 3"; isvis "お知らせ" && u s "c 129 250;s 2"; u s "c 213 131;s 1;k End;k shift+Home;t C:\\P\\$1.MDW;c 250 292;s 1;t $2;s 1;c 262 320;s 3"; show $1; }
SIX(){ part "$WA" 2 110 200; }
isvis(){ for i in $(xdotool search --name "$1"); do xwininfo -id $i | grep -q IsViewable && return 0; done; return 1; }
part(){ u p "c 216 61;s 2"; isvis 'セレクタ' || { echo "selector not shown"; return 1; }; u p "c $1;s 1;c 350 $((213+18*$2));s 1;${5:-s 0};c 243 308;s 1;m 300 400;s 1;m $3 $4;s 1;c $3 $4;s 2"; }
# make NAME "comment" function-that-places   (fresh program each time, two tries)
make(){ rm -f $W/wp/drive_c/p/$1.MDW $W/wp/drive_c/$1.MDW; for try in 1 2; do fresh; if $3; then shot pl_$1; sav $1 "$2"; [ -f $W/wp/drive_c/p/$1.MDW ] && { cp $W/wp/drive_c/p/$1.MDW $W/wp/drive_c/; return; }; shot fail_$1; fi; echo "retry $1"; done; }
opn(){ u o "c 48 61;s 3"; if isvis "お知らせ"; then u o "c 129 250;s 2"; fi; u o "c 150 $((132+$2*${ROW:-18}));s 1"; shot ob_$1; u o "c 262 312;s 3"; if isvis "お知らせ"; then u o "c 129 250;s 2"; fi; shot op_$1; }
