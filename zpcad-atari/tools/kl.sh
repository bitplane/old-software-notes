# kills my own driving scripts (not the emulator), found by their working folder
for p in $(pgrep -f 'reopen\.sh|set\.sh|g\.sh|go\.py'); do [ $p != $$ ] && case $(readlink /proc/$p/cwd) in *zpcad-atari*) echo kill $p; kill $p 2>/dev/null;; esac; done
sleep 2; cd $HOME/work/zpcad-atari; DISPLAY=:129 import -window root -crop 640x400+100+100 +repage shots/now.png
