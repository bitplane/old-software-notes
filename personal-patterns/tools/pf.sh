# source me: helpers for the print boxes
S=$HOME/tmp/oc-try-personal-patterns/scripts
P="python3 $S/pp.py"
pantbox() { $P click 708 560; sleep 1.5; $P click 478 427; sleep 2; }           # pants window -> Pattern Printing
field() { $P click $1 $2; $P key End BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace; $P type "$3"; }  # X Y VALUE
