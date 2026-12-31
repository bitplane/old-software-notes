W=$HOME/work/flash-cad; export DISPLAY=:260
P=$(cat $W/dbx.pid)
kids() { local p; for p in $(ps -o pid= --ppid "$1"); do echo $p; kids $p; done; }
T=$(kids $P); for p in $T; do kill -CONT $p 2>/dev/null; done
prev=
for i in $(seq 3 460); do
  f=$W/man/p$(printf %03d $i).png
  xdotool key Next; sleep 0.45
  import -window root -crop 640x350+192+184 +repage $f
  h=$(identify -format '%#' "$f")
  # line number bar excluded: compare text area only
  h=$(convert "$f" -crop 640x240+0+60 +repage -format '%#' info:)
  if [ "$h" = "$prev" ]; then echo same at $i; break; fi
  prev=$h
done
echo $i
for p in $T; do kill -STOP $p 2>/dev/null; done
