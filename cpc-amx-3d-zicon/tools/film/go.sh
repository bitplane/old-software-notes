# go.sh TAKE STEPSFILE [limit]
J=$(cd "$(dirname "$0")" && pwd)   # the work folder: these files go in its tools/
~/oldcad-data/tools/box env NOREC=$NOREC DATA=$DATA RECFROM=$RECFROM PXA=34460 PYA=34462 LIMIT=${3:-400} bash $J/tools/run.sh $1 $J/$2 2>&1 | tail -5
