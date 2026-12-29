# end Piste, wine, openbox and Xvfb that the scripts here started (close Piste first if you can)
. "$(dirname "$0")/env.sh"; H=$(dirname "$(readlink -f "$0")")
bash "$H/wine.sh" wineserver -k 2>/dev/null
for f in wine openbox xvfb; do [ -f "$W/$f.pid" ] && kill "$(cat "$W/$f.pid")" 2>/dev/null; done; true
