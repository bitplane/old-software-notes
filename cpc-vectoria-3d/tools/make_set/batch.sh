# tools/box timeout 590 bash .../scripts/batch.sh NAME... : draw each (fresh start, fresh disk), then reopen each from its own disk
W=~/work/cpc-vectoria-3d; cd $W/scripts
python3 -B draw.py "$@" || exit 1
for n in "$@"; do [ -n "$PRINT" ] && export PRN="-O system.printer=1 -O file.printer_file=$W/out/$n/printer.dat"; bash run.sh $n | tr '\n' ' '; echo " $n"; done
unset PRN
python3 -B draw.py -r "$@"
for n in "$@"; do bash run.sh o_$n $W/out/$n/vec.dsk >/dev/null; done
