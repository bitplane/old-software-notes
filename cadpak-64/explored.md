# CADPAK-64: what was explored (29 December 2026)

## For the writer
- **Manual** (covers everything; the checklist below follows it): Abacus *CADPAK-64 Instruction Manual*, 9th printing 1989,
  "Designed by Roy Wainwright, Copyright 1984". Text copy: `~/work/cadpak-64/dl/man.txt`.
  - https://files.commodore.software/reference-material/manuals/commodore-64-manuals/software-manuals/cadpak-64-instruction-manual-9th-printing-1989-oct.pdf
  - https://archive.org/details/cadpak-64-6th-printing-instruction-manual-abacus-software
  - https://archive.org/details/CADPAK-64_Instruction_Manual
- **Tried** (third and finishing passes): draw, rays, points, rubout, try again, pattern fill and pattern editor, pattern
  read, text sizes and character sets, special font, zoom, object editor, object read/save, use objects, copy (point
  extract, turn and mirror copy in), measure, utilities, the disk menu, small print to a file. Then `../guide.md`;
  see `review.md`.
- **Only from the manual:** block extract and block copy in, divide mode, LINE slopes other than any, fill stop and F4,
  large print, light pen and mouse versions, `SIZEPRG`, object and pattern CLEAR.
- **Open:** why MIRROR gave unmirrored copies (typed points); SWAP hang.
- Test files: `../testdata/README.md` (both sets). Layouts of `p.`, `o.`, `z.`: `format.md`.

### Traps (seen)
- **Never save on the program disk.** A working copy of disk 1 with a file saved on it (`p.box-outline`) no longer
  started: `LOAD` and `RUN` ended back at the BASIC start banner. A fresh copy started. Seen with one used copy; the
  cause (copy protection?) is our guess. Keep the program disk write-protected and save to a data disk (`DI`, `U`, 9).
- **A menu that ignores letters: press F1 and type them again.** Seen many times: after looking at the picture with
  F7 and coming back with F1, after returning from a function, after the pattern editor. This fixed every case.
- Older guess about lost letters: Menu commands are two letters. If one letter is lost the menu stays one letter out of step and seems dead or opens
  the wrong thing (`BO` BO typed ended in OBJECT/FONT MGR). Our explanation; typing one space between tries is meant to
  realign it (not proven).
- **Hang after SWAP:** `SW`, F7, F1, F1, `SW`, F7, F1, F1: the empty graphic screen stayed, F1 dead, the program
  looping in BASIC's ROM ($A613-$A633). Restart was the only way out. Seen once.
- The hang at a save did **not** return: 8 pictures were saved one after another in one session, and more later. So it is
  not "the second save"; cause unknown. A file just saved can list as `*prg`, 0 blocks, until the next disk operation.
- Seen once: saving a second picture hung at `file name? box` (program looping in BASIC's ROM, file not written) after:
  save `ellipse`, CLEAR, BOX by coordinates, `DI` `S`. Restart was the only way out. Save often.
- After a restore, F7 showed the picture; F1 goes to the main menu. F5 showed the menu text but letters were then ignored until F1.
- In the object zoom view F1 does nothing; only RETURN leaves it.

### Exact key order (tried; wording as on screen, which is lower case)
Start: `LOAD"KBCADPAK-64",8`, `RUN`. Screen `cadpak-64 / keyboard`, `printer`, 1=epson 2=okidata 3=cbm 1525 4=prowriter
5=cbm 1526 6=siemens pt88 7=okimate b/w 8=okimate color 9=prowriter 8510sc color 10=epson-user port, `selection?`:
`3` RETURN. `size:(s)mall (l)large`: `S`. Then `paper size:in`, `4.5625 width?` RETURN, `3.21875 height?` RETURN,
`ext dimens'ns?` RETURN, `# per in?` RETURN. Main menu.

Main menu text: `cadpak-64 (c)1985 rc wainwright`; points, draw, arc, line, measure, rays, clear, box, try again!, circle,
utilities, ellipse, copy, fill, disk/save/restor, text, swap, zoom, object/font mgr, use objects, print, rubout; top right
`screen 1 / color 1 / write`; bottom `c=:key #:div:screen2=` (`#` here is the left-arrow key).

Point entry: Commodore key, `A`, type `x,y`, RETURN (inches from lower left). F1 = main menu.

| command | keys |
|---|---|
| CLEAR | `CL`; `clear yes/no`: `Y`; `pen` (colours 1-16) `color #?`: `1` RETURN; `screen` `color #?`: `2` RETURN; `S`; RETURN x4 |
| LINE | `LI`, `S` or `D` (solid/dashed), `A` (any slope), point, point, F1 |
| BOX | `BO`, point, opposite point, F1 |
| CIRCLE | `CI`, centre, radius point at 3 o'clock, F1 |
| ARC | `AR`, end, end, centre, F1 |
| ELLIPSE | `EL`, end of long axis (.5,1.6), one side (2.25,2.3), centre (2.25,1.6); wait, it computes slowly; F1 |
| FILL solid | `FI`, `S`, point inside |
| TEXT | `TE`, `3` (UC/LC), `N`, point, type, F1 |
| Disk unit | `DI`; menu: new, file scratch, validate, unit chg(dev), all-directory, change filename, save, directory, restore; `U`; `dev (8)?` `9` RETURN; the disk menu stays open |
| Save | (`DI`) `S`; `file name?` (the last name is shown at the left); name without `p.`, RETURN |
| Restore | (`DI`) `R`; name, RETURN; main menu comes back; F7 shows the picture, F1 returns |
| Object editor | `OB`; `objects/font`: read, directory, editor; `E`; `objects/font editor`: modify, read, directory, save, clear; `M`; the object sheet (screen 2) with a blue cursor in the middle; cursor keys, RETURN; zoom view: 16 x 16 dots, bottom line `# force off : c= force on`; RETURN back to the sheet; F1 back to the editor menu |

Not tried in the object editor: CLEAR, drawing a pixel, SAVE. Manual: cursor keys move the white dot, left-arrow = off,
C= = on, CTRL = flip.

### Disk 1 directory (read with c1541)
`cadpak-64 v5`: lpcadpak-64, kbcadpak-64, mousecadpak-64 (start programs); cadxxx, cmdmain, cadpak, caddir, cadmain,
cmdpak, cmdxxx, kadxxx, kadpak (modules); z.fill.p (fill patterns); cadpat, cmdpat, kadpat (pattern editor, by name);
s.size (SEQ); p.tutor parts, p.start shuttle, p.usa outline (supplied pictures); o.tech font, o.3-d font, o.old english,
o.tutor objects (supplied object/font sheets); cadp 1 ... cadp 10 (4 blocks each; printer modules, our guess).

## Checklist
`[x]` tried to completion, `[ ]` open. Manual section numbers in brackets.

### Start and setup
- [x] Load keyboard version, printer type, size S, paper 4.5625 x 3.21875 in (6)
- [x] Clear screen: `CL` `Y`, pen 1, screen 2, `S`, RETURN x4 (7.15); prompts in the table above
- [ ] Large size, other units and units per inch (manual only)
- [ ] Light-pen and mouse versions, `SIZEPRG` (manual only)

### Third pass: what was done and seen (screen wording; points typed with C= `A` `x,y`)
- [x] DRAW `DR`: set the start point; each cursor key moves 1 pixel; RETURN draws from the last point to here; F1 ends.
      (.5,2.2), 30 right, RETURN, 20 down, RETURN gave two straight segments.
- [x] RAYS `RA`: common point, then each end point; F1. `testdata/p.rays`
- [x] POINTS `PO`: goes straight to the graphic screen (no single/spray choice in the keyboard version); each point set
      is one dot. `testdata/p.points`
- [x] RUBOUT `RU`: a point typed at (2.25,1.6) erased at once the 8 x 8 cell above and right of it; RETURN again left
      it as it was; F1. (Manual: RETURN erases the cell at the cursor.)
- [x] TRY AGAIN `TR`: says nothing and stays on the menu; the box drawn just before was gone from the picture, the
      earlier rays stayed. F4 inside a function not tried.
- [x] FILL pattern `FI` `P`: menu `pattern use / read / directory / editor`. `U`: seven patterns down the right side, a
      blue target beside the 2nd (bricks); cursor down/up moves it, RETURN takes it, then set a point inside.
      `testdata/p.pat1`, `p.pat4`
- [x] Pattern editor `FI` `P` `E` (loaded from drive 8): `pattern modify / read / directory / save / clear`. `M`: list,
      RETURN on the marker: four copies of the pattern (16 x 16 squares), white dot in the lower right copy, bottom line
      `<- force off : c= force on  exit`. Cursor keys move, C= sets a dot. **To leave:** move right onto `exit` and RETURN
      (back to the editor menu). RETURN elsewhere does nothing; F1 goes straight back to CADPAK (then F1 once more).
- [x] Editor `S`: `file name?` with the last name shown; typed `test` -> `z.test` on unit 9. `D`: lists
      `1=3 "z.test" prg`, `key # & ret (0=relist)`: a number past the end (9) leaves. F1 reloads CADPAK, screens come back;
      the edited pattern was still in use (`testdata/p.patmod`).
- [x] (see below) Pattern READ `FI` `P` `R`: prompt `z.` + last name, `file name?`; we typed `z.test` (probably doubling the prefix);
      back to the main menu without a message, effect not checked. CLEAR not tried.
- [x] TEXT `TE`: `f1 to quit`, `1` / `2` uc/(symbols) normal/reversed, `3` / `4` up/lo normal/reversed, `special font`;
      then `normal size` N, `height x2` H, `width x2` W, `large` L; set the point, type, F1. `testdata/p.sizes`
- [x] (see below) MEASURE `ME`: after both points ((1,.5), (3,2.5)) the text screen kept only `in`, `last= 1 .5`,
      `abs,rel or crsr(a/r/c)`, `input x,y? 3,2.5`; no DX/DY/distance appeared (waited 90 s of warp). F1 left. Twice.
      Second point by cursor keys not tried.
- [x] ZOOM `ZO`: set a point -> 40 x 24 dots as squares, white dot in the middle, `<- force off : c= force on`;
      RETURN, then F1. Editing a picture's dot there not tried (the same keys worked in the editors).
- [ ] SWAP `SW`: menu then says `screen 2`, F7 shows it (empty, with frame). Swapping back ended in the hang above.
- [x] Object editor `OB` `E` `M`: sheet with blue cursor in the middle, RETURN: 16 x 16 dots, draw with cursor keys and
      C=, RETURN: back to the sheet; F1: editor menu; `S`: `o.` + last name, `file name?`; typed `obj` -> `o.obj`
      (37 blocks); F1, F1: main menu. `testdata/o.obj`
- [x] `OB` `R`: `o.obj`, `file name?`; the sheet loads. Also done again after a restart; the main menu's bottom line
      then reads `screen2=o.obj` (the name of what is in screen 2).
- [x] USE OBJECTS `US`: without a set read from disk it says `load obj/font` / `any key` (seen right after making the
      object and then clearing the screen, so read the `o.` file first). After `OB` `R`: `objects/font normal / mirror /
      turn`. `N`: sheet, RETURN on the object, lower left (.5,.5), upper right (.74,.76): drawn at original size.
      One more point (1.2,.5) alone drew no second copy that we saw (manual says it should).
      `T`: RETURN, (3,1.6), then (2.5,1.1) below-left: turned 180 degrees, same size. `testdata/p.useobj`
- [x] UTILITIES `UT`: menu `color/mode`, `dwg cursor`, `rvs scrn`, `sound` (first letters highlighted). Entries not tried.
- [x] PRINT `PR` (printer 3, CBM 1525, VICE raw file): screen `size >small / large`; `S` sent 9433 bytes to the printer and returned.
      `L` and RUN/SPACE abort not tried. A picture of the printout was not made.
- [x] DISK SAVE/RESTORE: after a restart pictures pat1, pat4, patmod, text-n, text-l, sizes, rays, points, useobj all
      restored (`R`, name without `p.`, then F7). `testdata/reopened/`

### Drawing (main menu)
- [x] Line, solid, any slope: `LI` `S` `A` (7.2). (.5,.5)-(3,2.5). `testdata/p.line-solid`
- [x] Line, dashed: `LI` `D` `A`. `testdata/p.line-dash`
- [ ] Line slopes jointed, horizontal, vertical, parallel to last, right angle (manual only)
- [x] Box: `BO` (7.4), by cursor keys, on top of a line. `testdata/p.linebox`
- [x] Circle: `CI` (7.5): centre (2.25,1.6), radius point (3.25,1.6); drawn oval on screen on purpose so it prints round
- [x] Arc: `AR` (7.13): end points (1,1) and (3,1), centre (2,2), in that order. `testdata/p.arc`
- [x] Ellipse (7.6): `EL`, long end (.5,1.6), side (2.25,2.3), centre (2.25,1.6). `testdata/p.ellipse`, reopened (`testdata/reopened/p.ellipse.png`)
- [x] Fill solid: `FI` `S`, then a point inside (1,1); seen on screen, box turned black
- [x] Text: `TE`, `3` (UC/LC), `N` (normal size), point (.5,2.5) by `C=`, typed `Test 123` (screen showed `Test   123`: the space was likely doubled by the key script), seen on screen

### Screens, copying, objects (finishing pass; shots in the job folder's shots4/)
- [x] COPY `CO`: one-letter menu `E` extr-blk, `C` copy in-blk, `P` pt extr, `M` mirror copy in-pt, `T` turn copy in-pt.
      `P`: two corners, menu returns (extracted.png). `T`: first (2.5,.9), second (.5,.2) below-left: 180 degrees
      (turned.png). `M`: second point left and above gave an unmirrored copy to the right of the first point, clipped at
      the screen edge (u-mirror.png). F1 or F5 leaves. `E`, `C` not tried.
- [x] Special font: `TE` then **`S`** (the manual says 5), lower left, upper right, type `Abc` (g-typed.png). Font loaded
      with `OB` `R` after picking `o.old english` from `OB` `D` (typing the name over an older one gave error 62).
      HOME left the grey cursors up; F1 returned.
- [x] MIRROR for objects `US` `M`: second point left-and-above and left-and-below both gave an unmirrored M (f-mirr.png,
      h.png).
- [x] MEASURE with cursor-set points: x 2.894 y 2.253 dx 1.183 dy .644 dist 1.347 (inches). One dot = 1/70 x 1/62 in.
      A cursor key held in warp repeats: turn warp off to steer.
- [x] Pattern READ `FI` `P` `R`, name `test`: pattern memory $C840-$CA3F then matched `z.test` byte for byte.

### Disk, print, utilities
- [x] Disk menu `DI`: `U` unit change (9), `S` save (7.19). After `S`, type the name (`p.` is added); main menu returns.
      The unit starts at 8 again after each start: forget `U` 9 and the save goes to the program disk.
      The menu reads: NEW, FILE SCRATCH, VALIDATE, UNIT CHG(DEV), ALL-DIRECTORY, CHANGE FILENAME, SAVE, DIRECTORY, RESTORE.
- [x] Restore (`R`), done in the first save test (`../try.md`)
- [x] DIRECTORY, ALL-DIRECTORY: entries `1=37 "p.rays" prg`, `291 blocks free.`, `key # & ret (0=relist)`; 0 relists, 99 leaves.
- [x] CHANGE FILENAME: `new=old` `?`, typed `p.dots=p.points`. FILE SCRATCH: `file name?`, `p.dots`. Checked with c1541:
      file gone, 37 blocks freed.
- [x] NEW on a spare disk: `name?` `mydisk`, `id?` `ab`: c1541 shows `"mydisk" ab`, 664 free. VALIDATE: ran, menu back.
- [x] UTILITIES: `C` colour screen (1-16, `pen->`), `color chg`/`write`/`erase`/`rvs`; `C` `C` 7 changed the colour, `R`
      showed `rvs` on the menu. `D`: `spacing`/`priority`; spacing `current value = 1 in`, `I` `I` -> 1.5, `D` -> 1.25.
      `R` rvs scrn: black screen, white lines (u-rvs.png). `S` sound, `D` `P` priority: toggle silently. ERASE not drawn with.
