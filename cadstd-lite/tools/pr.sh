# pr.sh OUT CMDS: runs commands; every "P" takes the prompt line and every "G" the drawing area; joins all into OUT
cd ~/tmp/cadstd-lite-learn; o=$1; shift; a=(); p=(); g=(); n=0
for c in "$@"; do case $c in P) n=$((n+1)); a+=('s .25' "shot pp$n 420x18+0+731"); p+=(pp$n);; H) n=$((n+1)); a+=('s .3' "shot pp$n 512x384+0+0"); g+=(pp$n);; G) n=$((n+1)); a+=('s .3' "shot pp$n 810x612+0+72"); g+=(pp$n);; F) n=$((n+1)); a+=('s .3' "shot pp$n 1024x768+0+0"); g+=(pp$n);; *) a+=("$c");; esac; done
./u "${a[@]}"; L=(); [ ${#p[@]} -gt 0 ] && { python3 -I sheet.py bb 2 ${p[@]}; L+=(bb); }; python3 -I sheet.py $o 2 ${L[@]} ${g[@]}
