W=~/work/cpc-vectoria-3d; cd $W/scripts; python3 -B print.py "$@"
for n in "$@"; do mkdir -p $W/out/p_$n; PRN="-O system.printer=1 -O file.printer_file=$W/out/p_$n/printer.dat" bash run.sh p_$n $W/out/$n/vec.dsk >/dev/null; ls -l $W/out/p_$n/printer.dat 2>/dev/null | cut -c25-60; echo " $n"; done
