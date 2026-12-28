#!/bin/bash
# movie-frames.sh PatternEditorProject|Yardage|PrintStyle [seconds between frames]
# Plays one of the maker's ScreenCam movies and saves frames in $PM_WORK/movies/NAME/.
# Stops after 45 s without a new picture, or after 12 minutes. Stops the prefix's wine when done.
. "$(dirname "$0")/env.sh"
here=$(dirname "$0"); "$here/xvfb.sh" >/dev/null || exit 1
out=$PM_WORK/movies/$1; step=${2:-4}; mkdir -p "$out"
(nwine 'C:\BoutiqueDemo\Movies\Scplayer.exe' "C:\\BoutiqueDemo\\Movies\\$1.scm" >"$PM_WORK/movie.log" 2>&1 &)
sleep 12
last=; same=0; t=0
while [ $t -lt 720 ]; do
    f=$out/$(printf 't%04d' $t).png
    import -window root -crop 810x600+100+80 +repage "$f"
    h=$(identify -format '%#' "$f")
    if [ "$h" = "$last" ]; then rm "$f"; same=$((same+step)); else same=0; last=$h; fi
    [ $same -ge 45 ] && break
    sleep "$step"; t=$((t+step))
done
wineserver -k
echo "$1: $(ls "$out" | wc -l) frames in $out (about $t s)"
