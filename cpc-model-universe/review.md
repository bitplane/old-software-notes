# Review notes

**Proof run (29 Dec, fresh start):** first drawing followed through save, F10, restart and reload (12 lines, 8 verts).
**Corrected:** the arrow is the cursor and the cross the origin (guide had it the other way round); save as `b:cube`;
`Enter picture name:` belongs to EPSON, not TA/DI; code-only claims reworded.
**Now seen:** ESC leaves a prompt/colour list; CTRL+C after EXTEND (twice); TAB both ways; f2/f4/f6/f8 and F mode;
f9; OUTPUT > BASIC (testdata/CUBE_PLOT.txt); EPSON (ESC @, ESC 3, ESC * data, over 250K captured, end not seen);
BACKGROUND and FOREGROUND lists (background changed to SKY BLUE; a foreground change was not looked at).

**Not tried:** DESTROY (keys went in behind the Epson print), TA/DI, BORDER, EXT. FLAG SAME, VIEWPOINT 2 and 4,
joystick (script ran out of time before it), mouse, `run"model2`, `run"reader`, the demo's auto start.
**Seen once:** S against D turning; V reversal; ENLARGE -20; EXT. FLAG UPDATE adding nothing; 6 degrees in PARAMETERS
(shown after a non-numeric answer).
**From code or program texts only (worded so in the guide):** limit and error messages, the 250 shift, the colour
names (from memory), MODEL2/READER, demo auto start. Left out of the guide: 500 coordinate limit, fire = SHIFT on
joystick/mouse, VIEWPOINT 2/4 directions.

**Traps for scripts:** f7 was lost twice after cursor moves; menu taps get lost on a busy machine (check the
highlight); `mu.py` could read a half-redrawn number as 0 (now reads twice).

**Reader:** run over all the test drawings; every one decodes to what the panel showed.
