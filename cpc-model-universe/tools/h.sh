W=$HOME/tmp/oc-${JOB:-try-cpc-model-universe}; cd $W
D=166; . $W/kit/cpc-drive.sh; cpc_focus
# n taps of a key:  mv Right 20
mv() { local i; for ((i=0;i<$2;i++)); do tap $1; sleep ${3:-.06}; done; sleep .5; }
menu() { local i; for ((i=0;i<$1;i++)); do tap Down; sleep .4; done; tap Return; sleep ${2:-2}; }   # pick item (0 = highlighted)
M() { python3 $W/mu.py "$@"; }
save() { M k:Escape s:1.5 k:Down*7 k:Return s:2 k:Down*2 k:Return s:2; line "b:$1" 9; M k:Return s:2 k:Return s:3; }   # from design mode, back to design mode
op() { M k:Escape s:1.5 k:Down*$1 k:Return s:2; }   # design menu item: 1 viewpoint 2 position 3 enlarge 4 circle 5 extend 6 ext.flag
ctrlc() { xdotool keydown Control_L; sleep .15; tap c; sleep .1; xdotool keyup Control_L; sleep 3; }
tomain() { M k:Escape s:2 k:Down*7 k:Return s:3; }          # design mode -> main menu
msave() { M k:Down*2 k:Return s:2; line "b:$1" 9; }        # main menu -> save -> main menu
mload() { M k:Down*3 k:Return s:2; line "$1" 10; }         # main menu -> load -> main menu
todesign() { M k:Return s:3 k:Return s:5; }                  # main menu -> design mode
dsave() { M k:Down*7 k:Return s:3; msave $1; }              # design menu -> main menu -> save
