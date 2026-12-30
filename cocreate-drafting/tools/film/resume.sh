# resume.sh TAKE FROM : fresh program, scenes before FROM played without recording, FROM and later recorded, the opening last
cd $(dirname $0); export DISPLAY=:329; bash fresh.sh; bash reset.sh
python3 -c "import xd; xd.move(420,300)"
on=
for s in 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 01; do
  [ $s = $2 ] && on=1
  if [ -n "$on" ]; then timeout 900 python3 run.py $1 s$s; else python3 t2.py s$s; fi
done; echo DONE
