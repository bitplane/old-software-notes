# lib.sh - building blocks for drawing plans; source it on the emulator machine
cd $HOME/tmp/floorplan-3d-film; export DISPLAY=:451
M() { tools/m "$@" || { echo "stopped at: $*" >&2; exit 1; }; }
pt() { awk -v x=${1%,*} -v y=${1#*,} -v cx=${CX:-875} -v cy=${CY:-508} -v s=${S:-24.91} 'BEGIN{printf "%d,%d", cx+x/s+.5, cy-y/s+.5}'; }   # plan mm to screen dots
click() { for a in "$@"; do M m:$(pt $a) w:.25 $(pt $a) w:.45; done; }
new() { M k:Escape k:Escape k:ctrl+n w:1.2; }
saveas() { rm -f -- "w/$1"; M k:alt+f w:.3 k:a "wait:Save As" "f:C:\\fw\\$1" k:Return w:1; [ -s "w/$1" ] || { echo "not saved: $1"; exit 1; }; echo "$1 $(stat -c %s "w/$1")"; }
finish() { local p=$(pt $1); M r:$p w:.4 $((${p%,*}+35)),$((${p#*,}+12)) w:.4; }   # leave a tool by its right-click menu, at the place given
menu() { M k:alt+$1 w:.3 k:$2 w:.6; }              # menu letter, then command letter
walls() { local l=; menu c w; for p in "$@"; do click $p; l=$p; done; finish $l; M k:Escape; }   # draw walls through the points
dots() { M z:1126x802+312+107:$1; }
typed() { for a in "$@"; do M 118,923 f:${a%@*} w:.2 k:Tab w:.2 f:${a#*@} w:.2 k:Return w:.5 m:$(pt 0,-6000) w:.3; done; }     # next wall by LENGTH@ANGLE
twalls() { local s=$1; shift; menu c w; click $s; M m:$(pt 0,-6000) w:.3; typed "$@"; finish $s; M k:Escape; }           # walls from a start point by lengths and angles
pick() { M k:Escape 199,92 w:.2; click $1; M w:.3; }                                             # select what's at a place
props() { pick $1; M k:ctrl+f w:1.2; }
item() { M $((150)),$((191+16*($1-1))) w:.5; }                                                   # row of the list at the left
hinged() { menu c d; M 293,164 w:.6 54,306 w:.6; item $1; }                                       # hinged doors, row of the list
put() { M m:$(pt $1) w:.6 $(pt $1) w:.6; }
near() { local p=$(pt $1); M z:260x200+$((${p%,*}-130))+$((${p#*,}-100)):$2; }                    # small picture round a place
one() { new; walls 1000,500 5000,500; }                                                          # the wall every door pair starts from
room() { new; walls -2000,-1000 3000,-1000 3000,2000 -2000,2000 -2000,-1000; }                    # the room other pairs start from
insert() { M 289,534 w:1.5; }                                                                     # the green arrow under the list
storey() { M 160,92 w:.4 60,$((112+16*($1-1))) w:.8; }                                            # change location by its row
roofroom() { room; menu c r; item ${1:-16}; insert; M k:Escape k:Escape; }                       # the room with a roof, by its row
edge() { pick ${1:-500,-1500}; M k:ctrl+f w:1.2 "in:Asphalt Shingle Prop:140,45" w:.5; }         # size page of one roof edge
tool() { M $1,92 w:.6; }          # icons: 309 stairs 331 balustrade 353 column 375 cabinet 397 site 419 appliance 441 furniture 463 plumbing 485 electrical 507 accessories 529 slab 551 balcony 573 deck 595 landscape 617 fence 639 gate 661 driveway
esc() { M k:Escape k:Escape w:.3; }
load() { M k:Escape k:Escape k:ctrl+o w:1 "wait:Open" "f:C:\\fw\\$1" k:Return w:1.5; }
dxf() { rm -f -- "w/$1"; M k:alt+f w:.4 k:e w:1.2 "in:Save As:200,222" "f:C:\\fw\\$1" w:.3 "in:Save As:376,221" w:2.5; M wins | grep -a '"FloorPlan 3D":\|"Error"'; M k:Return w:.5; ls -la "w/$1"; }
lib() { M $1,92 w:1.2 293,164 w:.6 50,$2 w:1; }   # library tool, row of the drop-down tree
newdoor() { M 262,534 "wait:Rectangular Prop" w:.6 560,386 w:.2 "f:$1" 551,337 w:.5 "d:682,366" k:ctrl+a w:.1 t:$2 k:Tab w:.2 "d:682,386" k:ctrl+a w:.1 t:2050 k:Tab w:.2 ${3:-w:.1} w:.4 602,337 w:.5 521,533 w:.6 551,337 w:.5 z:634x386+403+287:nd 593,652 w:1.2; }   # Add New: name, width, click for the swing (474,556 left, 567,556 right)
own() { one; menu c d; M 293,164 w:.6 54,306 w:.6; item ${BASE:-5}; newdoor "$@"; }   # the usual wall, with one door type of our own and none of the maker's (needs the database without entry doors)
ownobj() { M 441,92 w:1.2 293,164 w:.6 k:End w:.3 k:Return w:.6 262,534 w:1.2 555,385 w:.2 "f:C:\\fw\\$2" k:Tab w:1 631,334 w:.4 440,400 w:.5 z:634x386+403+287:oo 525,334 w:.4 560,386 w:.2 "f:$1" 592,652 w:1.2; }   # our own .3ds, in millimetres, as a furniture type: name, file in C:\fw
grp() { M $1,92 w:1.2 293,164 w:.5 k:Home w:.2; for ((q=1;q<$2;q++)); do M k:Down; done; M k:Return w:1; }   # library tool, number of the group in its tree
size() { item $1; M 234,534 w:1.2 551,337 w:.5 z:634x386+403+287:$2 k:Escape w:.5; }   # picture of the Size page of row N
