#!/bin/bash
# igs.sh NAME... - on the other computer, with the maker's utility on screen: turn c:\work\NAME.igs into NAME.dsn, and save a picture of its report
export PATH=$HOME/tmp/surfcam-learn/tools:$PATH; cd ~/tmp/surfcam-learn
for n in "$@"; do m k:Escape w:.4 k:alt k:Down k:Right k:i w:1 "t:c:\\work\\$n.igs" k:Tab w:.2 k:Tab "t:c:\\work\\$n.dsn" k:alt+a w:2.5; import -display :351 -window root -crop 740x640+100+100 +repage -resize '560x560>' +dither -colors 16 PNG8:shots/r$n.png; m k:Return w:.4; done
