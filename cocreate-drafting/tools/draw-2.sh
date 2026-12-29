J=$HOME/work/cocreate-drafting-2
C="bash $J/scripts/cmd.sh"
# F NAME commands... : clear the drawing, run commands, store NAME.mi (plain) and NAMEZ.mi (compressed), picture
F() { local n=$1; shift; $C ../shots2/$n 'END' 'EDIT_PART TOP' 'DELETE ALL' 'CONFIRM' 'END' "$@" 'END' 'WINDOW FIT' "STORE MI ALL DEL_OLD \"C:\\work\\$n.mi\"" "STORE ALL DEL_OLD \"C:\\work\\${n}Z.mi\""; }
