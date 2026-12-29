# s.sh ACTION... : drive, then montage the shots taken into out.png
cd $HOME/work/input-cad-c64; bash scripts/drive.sh "$@"
l=(); for a in "$@"; do [[ $a == s:* ]] && l+=(shots/${a#s:}.png); done
(( ${#l[@]} )) && montage -label %t -geometry 360x272+3+3 -tile 3x "${l[@]}" out.png
