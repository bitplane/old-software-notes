# Campus Draft guide: how far it was checked (write stage, 29 December 2026)

Guide: `../guide.md`. Checked in Hatari 2.6.1 with EmuTOS 1.4 on displays 1558/1559.

## Followed in the running program in this stage

- German: the guide's whole first-drawing walkthrough (new A5, rectangle and circle by typed points, hatch at
  45 degrees / 5 mm with island, text, snap, distance dimension 110.0, DRA and PLT, quit, restart, load).
- German: layer create prompt, hide, refusal to hide the active layer, sheet information.
- German: trim in `keine` mode with the tick confirmed (first line still cut: now seen twice); fillet `keine`.
- German: snap; text eraser at the far end of an unrotated label (worked).
- German: **Undo**. It brings back erased circle and segments and removes drawn lines and a rectangle, all done
  since the tool was chosen; another tool commits. The earlier note "Undo did not restore the side" is wrong
  or incomplete.
- German Output: screen preview; offset 10.5 / -2.5 saved as `10` / `-3` in OUTPUT.SET and shown so after a
  restart (now seen twice); screen driver path restored; OUTPUT.SET field order confirmed (sixth string is
  the screen driver); Parameter menu headings.
- French: status-line prompt of every toolbar button; distance dimension (two points, then position).
- `read_campus.py` over all DRA, PLT and SYM in testdata (32 files) and on the walkthrough DRA: no failures.

## Only from the program's texts or the ST-Computer review (no manual exists)

Marked in the guide. Also the German tool names of symbol definition prompts, the meaning of most alerts,
pen widths, adjustable snap radius, contour tolerance, Campus CAD compatibility.

## Not tried

RS 232 C and Midi output; laser printing; printer drivers other than FX80; French walkthrough from start to
finish; French transformations, trim modes and Undo; German symbol definition and deletion (done in French);
Undo after move, copy, hatch, text or dimensions; desk accessories; memory alerts.

## Seen once

Waste bin does nothing; circle dimension refusing a label inside; symbol library compaction size; FX80 output
decoding; MP3200 parameters; French `TRACE.SYS` notice. French `System Error!` seen twice; not retried, by
instruction: no `.PLO` from the French release.

## For a reviewer to retry

Undo after hatching and move; whether the other FX/LQ/NEC drivers load; a way to call the listed commands that
have no button (line-attribute change, chained arcs, previous window, pan, edit text).
