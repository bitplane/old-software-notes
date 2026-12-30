# the closing and opening pictures: a fresh program, the saved drawing loaded again, parts smashed for show only (not saved)
cd $(dirname $0); export DISPLAY=:329; bash fresh.sh; bash reset.sh; python3 load.py
timeout 100 python3 run.py t1 s18; timeout 100 python3 run.py t1 s01; echo DONE
