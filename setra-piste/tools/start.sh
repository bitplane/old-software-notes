# start Piste 5: start.sh [SHOTNAME]
. "$(dirname "$0")/env.sh"; H=$(dirname "$(readlink -f "$0")")
setsid bash "$H/wine.sh" bash -c 'cd "$WINEPREFIX/drive_c/Piste" && wine Piste.exe; wineserver -w' >"$W/piste.log" 2>&1 &
echo $! >"$W/wine.pid"; sleep 12
bash "$H/x.sh" wins
bash "$H/x.sh" shot "${1-start}"
