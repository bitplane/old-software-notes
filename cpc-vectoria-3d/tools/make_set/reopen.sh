# one fresh start per drawing: load it from its own disk, picture (and a picture of the second object or the scene)
W=~/work/cpc-vectoria-3d; cd $W/scripts
python3 -B draw.py -r "$@" || exit 1
for n in "$@"; do bash run.sh o_$n $W/out/$n/vec.dsk >/dev/null; echo "$n $(tail -c 20 $W/out/o_$n/events.log | tr '\n\t' '  ')" >> $W/reopen.log; done
