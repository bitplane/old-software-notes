# Review notes: The CAD System V3.0D guide (29 Dec 2026)

Program by Stephen P. Nye, 1984. Run in VICE 3.9 x64sc in the box, two 1541 drives, joystick port 2. Two sessions.

## Tried
- Guide section 2 (first drawing) followed step by step in a fresh start: box, circle, line, DEL, save `first`, `Q`, restart, load:
  identical picture.
- Drawing: b B C d D a k h p l L s r R A P J j w x G z Z. E K F o O W(pick up, F1 save) f t n i u U y Y; `! = & # CLR DEL`.
- Colours, disk functions (menu, directory, prompts), all four save and load formats after restart, RLE inversion and `#`,
  Q then restart keeping the screen, MPS-801 `p` print, Figure Draw (repaired copy), FastCAD start, help menu, quit.
- Reader run over all files in testdata: no errors (the figure decoding was mirrored before and is fixed).

## From the manual or the program's texts only
- `L` release, `R` moving the hub, `p` off-screen case, `e` erase line (run once, result not inspected), DEL's limits,
  indicators for SG-10, 18 RLE positions, fire erasing in `t`, permanent settings in BOOT, default drive line.
- `c` by diameter (not saved separately), fire to zoom, DEL/space in `t`, printer menu choices other than `p`,
  SG-10 prompts, FastCAD's differences and its crash recovery, combined figure files.

## Not tried
1350 mouse; SG-10 routines; MPS `h`; stamp `x`, `v`, CLR; placing a copy with `W`; £ rotation in `f`; shift-RETURN in `t`;
RLE positions other than top left; `!` and `*` after save or load; one drive; Figure Draw load, DEL, CLR, other references;
FastCAD drawing commands; whether the `>` command and a new speed-0 value took effect.

## Seen only once
`K`, stamp modes, zoom editing, `t`, figure save with F1, MPS print (the turn), the Figure Draw repair, FastCAD, full-disk loss
(first session).

## Worth retrying
Full-disk loss; DEL in `t`; the SG-10 routines with an Epson-like printer; Figure Draw on another copy of the program (is the
damage only in this archive?).
