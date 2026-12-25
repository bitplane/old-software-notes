#!/bin/bash
# cmp.sh NAME... - my SVG beside the program's screen (the browser runs on the emulator machine without a window)
cd ~/tmp/isoptikon-learn/check
l=()
for f in "$@"; do python3 -I ../isoptikon.py -s svg/$f.svg ../ours/$f.iso; l+=(svg/$f.svg); done
ssh EMU_HOST mkdir -p tmp/isoptikon-learn/check 2>/dev/null
scp -q "${l[@]}" EMU_HOST:tmp/isoptikon-learn/check/ 2>/dev/null
ssh EMU_HOST "cd ~/tmp/isoptikon-learn/check; m=(); for f in $*; do env -u DISPLAY -u WAYLAND_DISPLAY nice timeout 40 google-chrome --headless=new --disable-gpu --user-data-dir=\$PWD/chrome --window-size=760,1200 --screenshot=\$PWD/\$f-me.png file://\$PWD/\$f.svg >/dev/null 2>&1; convert \$f-me.png -crop 762x607+19+217 +repage \( ../shots/\$f.png -bordercolor grey -border 1x0 \) +append \$f-both.png; m+=(\$f-both.png); done; convert \${m[@]} -append -colors 128 PNG8:cmp.png" 2> >(grep -v 8756 >&2)
scp -q EMU_HOST:tmp/isoptikon-learn/check/cmp.png . 2>/dev/null
