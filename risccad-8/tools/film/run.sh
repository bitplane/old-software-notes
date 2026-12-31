# run.sh - in the box: boot afresh, then take.py. REHEARSE=1 for a dry run.
. "$(dirname "$0")/env.sh"; export W N
bash $W/tools/boot.sh; cd $W/tools && DN=$N timeout ${T:-500} python3 -I -c 'import sys,runpy; sys.path.insert(0,"."); runpy.run_path("take.py")'
