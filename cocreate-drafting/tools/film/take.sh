# the whole take: a fresh program, then every scene; the opening is filmed last
cd $(dirname $0); export DISPLAY=:329; bash fresh.sh; bash reset.sh
python3 -c "import xd; xd.move(420,300)"
for s in 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 01; do timeout 300 python3 run.py $1 s$s; done; echo DONE
