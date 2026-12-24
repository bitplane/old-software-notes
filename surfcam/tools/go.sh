#!/bin/bash
# go.sh [-g WxH+X+Y] [-s SIZE] "m words" "m words" ... - on the other computer: do each group on :351, a picture after each, one montage here as shots/out.png
G=1024x768+0+0; Z=1024x768; [ "$1" = -g ] && { G=$2; shift 2; }; [ "$1" = -s ] && { Z=$2; shift 2; }
n=0; S="cd ~/tmp/surfcam-learn; export PATH=\$PWD/tools:\$PATH DISPLAY=:351; L=''; "
for a in "$@"; do n=$((n+1)); S+="m $a; sleep .5; import -display :351 -window root -crop $G +repage -resize '$Z>' +dither -colors 48 PNG8:shots/s$n.png; L=\"\$L shots/s$n.png\"; "; done
S+="montage \$L -tile $([ $n = 1 ] && echo 1x || echo 2x) -geometry +3+3 PNG8:shots/out.png"
timeout ${T:-400} ssh "$PC" "$S" 2>&1 | grep -v -e 8756 -e channel_setup -e setlocale; scp -q "$PC":tmp/surfcam-learn/shots/out.png ~/tmp/surfcam-learn/shots/out.png 2>/dev/null
