o=$1; shift; montage -label %t -pointsize 16 $(for f in "$@"; do echo shots/$f.png; done) -tile 2x -geometry 1024x576+3+3 shots/$o.png
