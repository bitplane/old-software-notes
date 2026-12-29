# INPUT-CAD V4: what was checked (29 Dec 2026)

Seen in the patched program (V4/1): everything the first pass saw, and now positions 5-9, `-` `+` at the cursor;
object editor (set and invert modes, D, F, I, L, CLR, X, Y, STOP, keep), F7 copy, F3 place; display F1-F8 (F7/F8 is
`LOESCHEN`, screen rebuild); changing a line pattern; circle, centre mark, arcs 0-255 and 256-767; reverse and graphic
characters; delete O D T N and DEL on a text and an object; disk menu, directory, status; Linien saved and loaded;
`arcs.g`, `arcs.l`, `square.g` reopened after a restart.

Guide corrected: angle 0 is at the bottom, anticlockwise; F7 copy asks for an object number and ends at the ZEICHNEN
menu; FUELLEN fills only right and down of the cursor; delete O keeps the definitions (booklet says otherwise).

Printing: tried with VICE's MPS-803 writing to files (`tools/startm.sh`), whole sheet and SHIFT+H. The program showed
BERECHNUNG and returned, three 480x700 pages were written, but page 1 has only two narrow garbled blocks at the left
edge and pages 2-3 are blank. So the guide has no VICE printing section. Cause not looked into (printer codes of the
preset against VICE's MPS-803 is one suspicion).

F4: sent by keycode (`xdotool key 70`) or into the keyboard buffer it works (`OBJEKTE : NEIN`). Sent by name
(`xdotool key F4`) the VICE window vanished, as before: a fault of the way the key was sent, not of the program.

Snapshots (`undump`) bring up a "Sound: initialization failed" box each time; move it off screen, or keys sent with
xdotool don't arrive (keyboard-buffer keys do).

Still open: `-` radius, SHIFT+S, delete LINIE by DEL with several items at one spot, device and tape, K (drive
command), printer form, colour POKEs, V4 without the patch, printed output.
Format open: object data packing, window top (bytes 6-7), circle byte 01.
