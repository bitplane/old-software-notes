# in the box: run.sh SCRIPT.py [args]. W = the work folder (roms/, prog.g64 = a fresh copy of the program disk,
# data.d64 = a formatted disk, voice/, raw/, cut/, shots/, script.txt and these files); SHOP = the workshop.
W=${W:?work folder}; SHOP=${SHOP:?workshop folder}; cd "$W"
D=150; X= ; O=
if ! [ -S /tmp/.X11-unix/X$D ]; then setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & X=$!; sleep 1.5; setsid env DISPLAY=:$D openbox >openbox.log 2>&1 </dev/null & O=$!; sleep 1; fi
LANG=C.UTF-8 timeout ${T:-900} "$SHOP/tools/sandbox" --display $D "$W" -- bash inner.sh "$@"
echo "rc $?"; [ -n "$X" ] && kill $O $X 2>/dev/null
