# server.sh - inside the sandbox: keeps KOMPAS running and does the jobs that do.sh drops into tmp/q
export W=$PWD WINEPREFIX=$PWD/pfx WINEDEBUG=-all LOCPATH=$PWD/locale LC_ALL=ru_RU.utf8 D='C:\Program Files (x86)\ASCON\KOMPAS-3D LT V8 Plus\Bin'
export CLOCK_SHIFT=$(( $(date +%s) - $(date -u -d "2006-06-01 09:00" +%s) ))
rm -f tmp/q/run tmp/q/done; echo ready > tmp/q/ready
while :; do
  if [ -f tmp/q/run ]; then mv -f tmp/q/run tmp/q/cur.sh; timeout 500 bash tmp/q/cur.sh > tmp/q/out 2>&1; touch tmp/q/done; fi
  [ -f tmp/q/quit ] && break
  sleep 0.4
done
wineserver -k
