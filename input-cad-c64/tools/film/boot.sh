# boot.sh DISK : fresh VICE without autostart
cd ~/work/input-cad-c64; bash scripts/stop.sh; bash scripts/startm.sh "$1"
for i in $(seq 60); do [ -S scripts/mon.sock ] && break; sleep 1; done; sleep 6
