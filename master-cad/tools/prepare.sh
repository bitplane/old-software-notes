# tools/box bash prepare.sh  -- builds work/st (drive C) from the original zip. Run once, on an empty work folder.
set -eu
W=$HOME/work/master-cad
S=$(cd "$(dirname "$0")" && pwd)
WS=${OLDCAD_WS:-$(cd "$S/../../../../.." && pwd)}
P=$WS/programs/master-cad
[ -e $W/st ] && { echo "$W/st exists already"; exit 1; }
mkdir -p $W/unpack $W/scripts $W/shots $W/st/AUTO
[ "$S" = $W/scripts ] || cp $S/* $W/scripts/
echo "$WS" > $W/ws.path
cd $W/unpack
unzip -n $P/original/master_cad_1_0_michtron.zip
python3 -I $W/scripts/msa2st.py master_cad_1_0_michtron_a.MSA A.st
python3 -I $W/scripts/msa2st.py master_cad_1_0_michtron_2.MSA B.st
for d in A B; do mkdir -p disk$d; MTOOLS_SKIP_CHECK=1 mcopy -s -n -i $d.st "::*" disk$d/; done
cp -r diskA/. $W/st/
mv $W/st/CONTROL.ACC $W/unpack/CONTROL.ACC.aside   # this desk accessory hangs the start under EmuTOS
cp diskB/AUTO/GDOS.PRG $W/st/AUTO/
cp diskB/OUTPUT.PRG diskB/PRINT.RSC diskB/PRINTCOL.RSC diskB/FX80.SYS diskB/LJET300.SYT diskB/FILENAME.OBJ $W/st/
cp diskA/HARDDRIV.E/ASSIGN.SYS $W/st/ASSIGN.SYS
