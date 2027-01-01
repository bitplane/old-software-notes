J=~/work/ultradesign; export DISPLAY=:479
set_() { echo "597,363,1 sleep:.4 Super_R+x sleep:.2 @$1 Return sleep:.4 597,377,1 sleep:.4 Super_R+x sleep:.2 @$2 Return sleep:.4"; }
bash $J/scripts/sym.sh sym-once "$(set_ 0 1)" 300,450
bash $J/scripts/sym.sh sym-at100 "$(set_ 0 1)" 530,409
bash $J/scripts/sym.sh sym-rot90 "$(set_ 90 1)" 530,409
bash $J/scripts/sym.sh sym-scale2 "$(set_ 0 2)" 530,409
bash $J/scripts/sym.sh sym-twice "$(set_ 0 1)" 530,409 301,450
bash $J/scripts/sym.sh sym-flip-x "$(set_ 0 1) 390,397,1 sleep:.5" 530,409
bash $J/scripts/sym.sh sym-flip-y "$(set_ 0 1) 390,397,1 sleep:.5 490,397,1 sleep:.5" 530,409
SYM=Pin bash $J/scripts/sym.sh sym-pin "$(set_ 0 1) 490,397,1 sleep:.5" 530,409
echo END >$J/syms2.done
