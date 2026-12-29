# Review notes

29 Dec 2026, second pass (text through the VICE monitor, see how-to.md):
- Reload confirmed for box, box-z30 and two: LOAD, choose the name, main menu (nothing drawn), VIEW shows the figures.
- Menu words answer only with the arrow at the very top (sprite y 50); at y 54 VIEW and EDIT ignored the button.
  This explains the earlier "figure never shown".
- Disk names start with byte $01, not a dot; LOAD ignores other names.
- Test files remade as listed in testdata/README.md; old two.seq and draw.d64 are in the work folder, old/.
- VIEW > MOVE asks ALL / ONE (seen once, by accident).

Still open:
- DISK > FILES: not reached (the one click meant for it landed in the VIEW menu).
- Exporter: not run. The main program's strings and menus show no command that saves a screen picture
  (FILES unexplored); the exporter reads one.
- Printing to a file: not tried. Program strings offer screen/printer under EDIT > LIST only.
- EDIT > LINES/LIST/ADD/DELETE, SCALE, DISTORT, MASTER, configure (program text only); completing a SCRATCH;
  what "SAVE AS ONE FIGURE? Y" writes; how to leave the VIEW menu.
