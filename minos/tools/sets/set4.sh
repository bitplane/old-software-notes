#!/bin/bash
# set4 - links that name their library, opening with and without it, breaking a link, packing and locking
cd ~/tmp/minos-learn; T=tools/make; W=boxes/free/pfx/drive_c/work
export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
$T cell-link-named-library f:TOP w:.4 f:XRET w:.5 row:1 w:.5 shot:zv0 134,768 w:.5 shot:zv1 167,781 w:.4 k:Return w:.5 k:Return w:.4 shot:zv2 z
fresh; m rest:cell-link w:1 shot:zv3
fresh; m rest:cell-link-named-library w:1 shot:zv4
mv $W/parts.clb $W/parts.away; fresh; m rest:cell-link-named-library w:1 shot:zv5; mv $W/parts.away $W/parts.clb
LIB=(f:TOP w:.4 f:CNLB w:.5 134,768 w:.4 k:Return w:.4 z)
$T cell-link-broken "${LIB[@]}" f:XRET w:.5 167,781 w:.4 k:Return w:.5 z f:UNLK w:.4 shot:zv6 T:20,4 w:.4 k:Return w:.4 shot:zv7 z
cp $W/parts.clb keep/parts-3.clb; fresh; m f:PKLB w:.5 shot:zv8 134,768 w:.4 shot:zv9 k:Return w:1 shot:zva; cp $W/parts.clb keep/parts-packed.clb; ls -l keep/*.clb; nap
