# f.sh - the film's view: 100 mm grid, 5.337 mm to a dot; 0,0 is the corner of the walls' lines
. ~/tmp/floorplan-3d-film/tools/lib.sh
CX=385.2; CY=583.8; S=5.533
typed() { for a in "$@"; do M 118,923 f:${a%@*} w:.2 k:Tab w:.2 f:${a#*@} w:.2 k:Return w:.5 m:$(pt 2000,-300) w:.3; done; }
twalls() { local s=$1; shift; click $s; M m:$(pt 2000,-300) w:.3; typed "$@"; finish $s; M k:Escape; }
setup() { ( CX=875; CY=508; S=24.91; new; M k:alt+t w:.5 278,60 "wait:Options" w:.8 592,485 w:.2 738,485 w:.2 "d:676,532" k:ctrl+a t:100 k:Tab w:.2 "d:821,532" k:ctrl+a t:100 k:Tab w:.2 682,647 w:1 469,61 "wait:Dimension Set" w:.4 "in:Dimension Set:128,43" w:.5 "in:Dimension Set:270,284" w:.2 f:150 w:.3 "in:Dimension Set:188,369" w:.8 313,61 w:.6 $(pt -100,2650) w:.5 $(pt 5500,-1800) w:1; ); }   # a new plan, ready for the film: off camera
rest() { M m:$(pt 4000,2550); }      # the mouse out of the way
outer() { menu c w; item 3; M $(pt 0,0) w:.4 m:$(pt 2000,-500) w:.3; typed 4052.4@0 2352.4@90 4052.4@180 2352.4@270; finish 0,0; M k:Escape; }
inner() { menu c w; click 2500,0 2500,2300; finish 2500,2300; esc; }
circle() { grp 353 2; M 262,534 "wait:Round Prop" w:.6 560,386 w:.2 "f:Turning circle 1525" w:.3 551,337 w:.6 631,457 w:.4 "d:681,366" k:ctrl+a t:1525 k:Tab w:.3 "d:681,427" k:ctrl+a t:5 k:Tab w:.5 486,337 w:.5 757,400 "wait:Color" w:.5 725,443 w:.3 648,625 w:.6 592,652 w:1; }
part() { local t0=$(date +%s.%N); [ "$MLOG" ] && echo "$t0 =$1" >> "$MLOG"; "$@"; [ "$MLOG" ] && echo "$(date +%s.%N) >$1" >> "$MLOG"; printf '%s %.1f\n' "$1" "$(echo "$(date +%s.%N)-$t0" | bc)"; }   # play one piece and say how long it took
. ~/tmp/floorplan-3d-film/tools/parts.sh
mksheet() { M 441,92 w:1.2 293,164 w:.6 k:End w:.3 k:Return w:.6 262,534 w:1.2 555,385 w:.2 "f:C:\\fw\\sheet.3ds" k:Tab w:1 525,334 w:.4 560,386 w:.2 "f:Toilet floor 1525 x 1420" w:.3 641,337 w:.4 440,400 w:.5 571,567 w:.1 571,567 w:.1 f:700 k:Tab w:.3 592,652 w:1.5; }     # our own green sheet, off camera
