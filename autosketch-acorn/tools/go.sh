# go.sh - from the RISC OS desktop: start AutoSketch and answer its set-up questions
# (mouse, mode 27, white/red, HP plotter 7475, plot to file). Nothing is remembered between runs.
. "$(dirname "$0")/env.sh"; cd $W; resume
if [ "$1" != started ]; then a k:F12 w:1 't:Obey HostFS::HostFS.$.GO' k:Return w:6; fi
a t:1 k:Return w:2 t:3 k:Return w:3 t:1 k:Return w:3 t:4 k:Return w:3 t:3 k:Return w:3 t:4 k:Return w:5
pause
