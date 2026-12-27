# Test tools

`fixtures.py` writes short original JIL command files into your own
writable Atari C drive. For each case, run `.read-macro MNAME.JIL` at
the JIL2D command prompt and wait for its Finished message. Command file
names have at most eight characters before the extension. JIL2D itself
creates the binary drawings.

`guest.sh` sends a typed JIL command to an already running hidden
session. Give it the command as one shell argument. Set `JIL_DISPLAY`
to the number assigned by the workshop and `JIL_STATE` to the copied
setup's session directory. Its other arguments pass to `input.sh`,
for example `w:2` to wait and `s:screen` to take a screenshot.
`input.sh` also supports `c:x,y`, `d:x,y` and `m:x,y` for clicks,
double-clicks and moves. Set `JIL_SHOTS` to choose a screenshot directory.

`jil2d.py DRAWING.DWG` reports the bytes in the documented subset and
`--svg OUTPUT.svg` produces a preview. It also reads the test FIG files.
