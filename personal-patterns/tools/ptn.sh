# source me. fresh: restart, load plain-a, open an empty Drawing window.  save NAME: picture, Close, Yes, type the name.
. $HOME/tmp/oc-try-personal-patterns/e2/pf.sh
E=$HOME/tmp/oc-try-personal-patterns/e2
dr() { python3 $E/dr.py "$@"; }
tool() { case $1 in select) y=180;; draw) y=202;; line) y=224;; delete) y=247;; pan) y=269;; addnode) y=293;; separate) y=315;; rotate) y=337;; undo) y=404;; close) y=571;; esac; $P click 306 $y >/dev/null; sleep 0.7; }
closeall() { $P wins | grep -q "'Drawing'" && { $P click 306 571; sleep 0.7; $P wins | grep -q "Pattern changed" && { $P click 514 413; sleep 0.7; }; }; 
  $P wins | grep -q "Pants Patterns" && { $P click 640 560; sleep 0.7; }; $P wins | grep -q "Select Styles" && { $P click 663 556; sleep 0.7; }; $P wins | grep -qi "blouses" && { $P click 544 563; sleep 0.7; }; true; }
fresh() { closeall; sh $E/load.sh plain-a.mes; $P click 675 278 >/dev/null; sleep 1.5; $P click 464 440 >/dev/null; sleep 1.2; }
save() { dr crop $1; $P click 306 571 >/dev/null; sleep 1; $P click 416 413 >/dev/null; sleep 1.2; $P type "C:\\PT\\$1.ptn"; $P key Return; sleep 1.5; ls -l $HOME/tmp/oc-try-personal-patterns/wine/drive_c/PT/$1.ptn; }
