# helpers, sourced by jobs (inside the sandbox)
cd $W
shot(){ import -window root ${2:+-crop $2} +repage $W/shots/$1.png; }
click(){ xdotool mousemove $1 $2; sleep 0.25; xdotool click ${3:-1}; sleep 0.5; }
key(){ xdotool key "$@"; sleep 0.4; }
wins(){ xdotool search --name . 2>/dev/null | while read i; do n=$(xdotool getwindowname $i); echo "$i $n"; done | grep -av '^[0-9]* $'; }
startk(){ pgrep -f KOMPASLT >/dev/null && return
  (LD_PRELOAD=$W/clock.so setsid wine explorer /desktop=cad,1024x768 start /wait /d "$D" KOMPASLT.Exe "$@" >$W/tmp/wine.log 2>&1 </dev/null &) ; sleep 12; (setsid $W/keepwin >/dev/null 2>&1 &); }
# js NAME [SECS] - js/lib.js + lib3.js + js/NAME.js through the program's scripting interface; prints its log
js(){ local c=$W/pfx/drive_c/work; : > $c/log.txt
  { cat $W/js/lib.js $W/js/lib3.js; echo "try{"; cat $W/js/$1.js; echo '}catch(e){L("ERR "+e.number+" "+e.message);} L("END"); LOG.Close();'; } | iconv -f utf8 -t cp1251 > $c/_run.js
  (setsid wine explorer /desktop=cad,1024x768 wscript 'C:\work\_run.js' >/dev/null 2>&1 </dev/null &)
  for i in $(seq ${2:-60}); do iconv -f utf-16 -t utf8 $c/log.txt 2>/dev/null | grep -q '^END' && break; sleep 1; done
  iconv -f utf-16 -t utf8 $c/log.txt | tr -d '\r'; }
pass(){ click 291 537; click 622 540; sleep 4; shot pass; }
main(){ xdotool search --name 'КОМПАС-3D LT V8 Plus - ' 2>/dev/null | head -1; }
title(){ local w=$(main); [ "$w" ] && xdotool getwindowname $w; }
# op FILE - open C:\draw\FILE by the scripting interface, show all, picture shots/FILE.png; FAIL unless the title names it
op(){ printf 'start(); d=k.Document2D(); L("open "+d.ksOpenDocument("C:\\\\draw\\\\%s",false));\n' "$1" > $W/js/_o.js; js _o 30 | grep -v END
  sleep 0.5; key F9; sleep 1; case "$(title)" in *"$1"*) shot "op-$1" 994x576+28+104; echo "ok $1";; *) echo "FAIL $1: $(title)";; esac; }
cl(){ click 1014 40; }
killk(){ pkill -CONT -f "KOMPASLT|winedbg"; pkill -9 -f "KOMPASLT|winedbg"; wineserver -k; sleep 2; pkill -x keepwin; }
# opall FILE... - open each, picture, close; a sheet of the pictures in shots/sheet.png
opall(){ local s=() f; for f; do op $f >> $W/shots/op.log 2>&1; cl; s+=($W/shots/op-$f.png); done; montage -label '%t' "${s[@]}" -tile 4x -geometry 360x+3+3 $W/shots/sheet.png; grep -c '^ok' $W/shots/op.log; grep FAIL $W/shots/op.log; }
# opall FILE... - one script instance opens each file in turn and waits; the shell takes the pictures
opall(){ local c=$W/pfx/drive_c/work s=() f i; killk; rm -f $c/next $c/shown
  { echo 'start(); var F=['; for f; do printf '"%s",' "$f"; done; echo 'null]; var FS=new ActiveXObject("Scripting.FileSystemObject");
for(var i=0;F[i];i++){ d=k.Document2D(); var r=d.ksOpenDocument("C:\\draw\\"+F[i],false); var m=FS.CreateTextFile("C:\\work\\shown",true); m.WriteLine(i+" "+r); m.Close();
 while(!FS.FileExists("C:\\work\\next")) WScript.Sleep(200); FS.DeleteFile("C:\\work\\next"); d.ksCloseDocument(); }'; } > $W/js/_a.js
  (js _a 400 > $W/shots/oplog.txt &); i=0
  for f; do local n=0; until grep -q "^$i " $c/shown 2>/dev/null; do sleep 0.3; n=$((n+1)); [ $n -gt 100 ] && { echo "STUCK at $f"; return; }; done
    [ $i = 0 ] && { sleep 3; click 767 16; sleep 1; (setsid $W/keepwin >/dev/null 2>&1 &); sleep 1; }
    sleep 0.6; key F9; sleep 0.8; case "$(title)" in *"$f"*) shot "op-$f" 994x576+28+104; echo "ok $f" >> $W/shots/op.log;; *) echo "FAIL $f: $(title)";; esac
    grep -q "^$i true" $c/shown || echo "open false $f"; rm -f $c/shown; touch $c/next; s+=($W/shots/op-$f.png); i=$((i+1)); done
  sleep 1; montage -label '%t' "${s[@]}" -tile 4x -geometry 360x+3+3 $W/shots/sheet.png; echo "pictured $i"; }
op3(){ key ctrl+o; sleep 1.2; click 450 504; xdotool type --delay 60 "C:\\draw\\$1"; sleep 0.5; key Return; sleep 3; }
opall3(){ local s=() f i=0; killk; echo 'start();' > $W/js/_s.js; js _s 60 >/dev/null; sleep 4; (setsid $W/keepwin >/dev/null 2>&1 &); sleep 1
  for f; do op3 "$f"; case "$(title)" in *"$f"*) xdotool keydown 37 key 75 keyup 37; sleep 0.6; key 75; sleep 1.2; xdotool mousemove 1200 900; sleep 0.4; shot "op-$f" 989x570+30+106; echo "ok $f"; click 1010 44; sleep 1; key n; ;; *) echo "FAIL $f: $(title)";; esac; s+=($W/shots/op-$f.png); done
  montage -label '%t' "${s[@]}" -tile 4x -geometry 360x+3+3 $W/shots/sheet.png; }
