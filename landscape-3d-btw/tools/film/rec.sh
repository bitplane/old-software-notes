# inside tools/box: record the guest screen while take.py works the program
: "${FILM_WORK:?set FILM_WORK and WORKSHOP}"
cd $FILM_WORK
rm -f cap/stop
timeout 700 python3 tools/grab.py > cap/grab.log 2>&1 &
F=$!
sleep 1
timeout 560 python3 tools/take.py
echo take $?
sleep 1
touch cap/stop; wait $F
cat cap/grab.log
ls -l cap/take.mkv
