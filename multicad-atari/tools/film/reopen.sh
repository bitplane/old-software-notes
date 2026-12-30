cd ~/work/multicad-atari; bash scripts/stop.sh; WS=${WS:?} timeout 40 bash scripts/start.sh >/dev/null 2>&1; timeout 70 python3 scripts/reopen.py; bash scripts/stop.sh all
for p in hatari xvfb; do kill -0 $(cat $p.pid) 2>/dev/null && echo "$p still running" || echo "$p stopped"; done
