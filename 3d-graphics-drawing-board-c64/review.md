# Review notes: what `guide.md` rests on

Sources: the running program (VICE 3.9 x64sc), Glentop's 1986 manual (address in `explored.md`, retold, marked
`(manual)` in the guide), the program's own strings. Details of each try are in `explored.md`.

## Followed in a freshly started program with keyset joystick input
Worked example: cube drawn (the script lost one tap in 20 on some legs, so it came out 39 x 38 x 38), 8/12 counts,
rotate to beta 30 gamma 25, save as `CUBE40`, quit with Alt+Q, restart, load: `points : 8, lines : 12`, `ok`, turned
cube on the drawing screen. Also: auto line removal, overwrite prompt, erase all, `load:` with bare RETURN.

## Tried earlier (scripted, patched joystick port)
All main-menu buttons and 12 tools except as listed below.

## Only from the manual
Demo start with RUN/STOP; keyboard keys other than `2` and CTRL; sounds; autofire; 256-point limit; 15-character names;
RETURN alone leaving `save:`; F7/F1 loading (only the prompt was seen); what loading does to what is on screen (table);
manual line removal's double press; value ranges of the numbers; zoom limits; z-axis rolling recipe (the last
step, turning gamma back, is ours); deleting with BASIC (the `S0:?NAME *` command itself was not run).

## Not tried
MPS-802 and `enlarge` printing or plotting; load Koala; loading a picture over a model; subpart load into an existing
model; combining with only fixed/unfixed mixtures; more than a few dozen points; port 1 joystick; a real C64 or 1541.

## Seen once
Keyboard-or-joystick lock (two runs, one each way); demo leaving perspective changed; subpart file format with its odd
`00 00 2F` ending; manual line removal `draw`/`remove`; koala file; plotter output; combine with three subparts.

## Retry first
The input lock (start, press CTRL during the demo, try the joystick); whether a joystick push also ends the demo (in one
run a load worked after pushing during the demo); manual line removal; a subpart file loaded on top of a model.
