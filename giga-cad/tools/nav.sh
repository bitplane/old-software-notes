# nav.sh exit | save NAME | load NAME | edit | back   - menu walks in Giga-CAD (run inside tools/box).
# NAME: letters and digits only. Fixed waits in warp: keys typed before a prompt is up are lost.
cd ${W:-$HOME/work/giga-cad}; g="python3 scripts/g.py"
wp(){ $g mon:'warp on' w:$1 mon:'warp off' w:1.5; }
case $1 in
 exit) $g g:329,51 f; wp 3; $g k:space; wp 14;;                          # editor -> main menu
 save|load) k=b; [ $1 = load ] && k=a                                      # main menu -> Disk, A or B
   $g g:133,51 f; wp 5; $g k:$k; wp 6; $g t:$2 w:2 s:prompt-$2 enter; wp 12;;
 back) $g k:End; wp 4;;                                                    # Disk menu -> main menu
 edit) $g g:48,51 f; wp 3; $g k:space; wp 18;;                             # main menu -> editor
esac
