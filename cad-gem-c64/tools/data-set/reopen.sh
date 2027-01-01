# reopen.sh NAME... : fresh program, LOAD disks/NAME.d64, VIEW (picture), EDIT > LIST > PRINTER (out/NAME.list.txt)
. ~/work/cad-gem-c64/scripts/l.sh
mkdir -p $W/pics
for N in "$@"; do
  : > $W/print.txt; fresh
  mmenu $MDISK; sure $DLOAD; attach $W/disks/$N.d64; fire; sleep 1; warp on; settle 6; warp off; shot list_$N
  goto 40 62; a=$(h); fire; warp on; changed "$a" 50 load; settle 8; warp off; attach $W/cadgem.d64
  mmenu $MVIEW; warp on; settle 8; warp off; settle; shot open_$N; cp $W/shots/open_$N.png $W/pics/$N.png
  vmenu; leave
  mmenu $MEDIT; shot edit_$N
  nf=$(python3 -B -I -c 'import sys;print(int(open(sys.argv[1],"rb").read().split(b"\r")[2]))' $W/out/$N.seq)
  if [ $nf = 1 ]; then warp on; prlist; warp off; cp $W/print.txt $W/out/$N.list.txt; echo "$N reopened: $(wc -l < $W/print.txt) list lines"; else echo "$N reopened, $nf figures, no list"; fi
done
