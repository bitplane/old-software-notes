# Wild Things!: for the reviewer

`../guide.md` is written from `explored.md`, `format.md`, the maker's two PDFs and the Read Me.
Stages: 1 start, 2 explore (styles, settings, pockets), 3 explore (screens, print, embroidery,
format), 4 write and check.

## Tried in the running program

Run in wine 11.0 only, never on a real Windows PC and never on paper.

- All 31 styles, all pocket choices with and without Flap, every size list's ends in inches.
- Welcome screen, main menu, Units, About, Print Setup, every print screen control, printing to
  PostScript, every Embroidery menu item, the files written and showing them again (`testdata/`).
- Rechecked in stage 4: files written at the Print click, before Print Setup; Cancel still opens
  the print screen; yellow pages still limit the print under Piece Select; the Slippers sheet
  shows the Wraps sizes; arrow keys after a default; cm lists and the unit-change trap; Diameter
  back to 5; an emptied box keeps the last value; Flap staying with No Pocket; right click on the
  sketch (with and without zoom) and on the Embroidery drawing kills the process; right click on
  the pattern and pocket windows does not; no printer gives the two messages; Group with nothing
  and with one piece selected; a typed rotate angle (30); Proportional unticked; Delete on a
  picture and on a piece; reopening a kept Tote by read-only files with nothing chosen first.

## Corrected in stage 4

- The sketch window does **not** survive a right click after zooming: the process dies and the
  old picture stays on the hidden display.
- Group with nothing selected **does** give a message. The vanishing piece happens with one
  piece selected.

## Only from the help, sewing instructions or program files (worded so in the guide)

- Where each measurement is taken; pocket sizes are finished sizes; flap a third of the height.
- All yardages, levels, notions and cutting lists. The table of label/instruction differences
  compares the sewing PDF with labels read from the saved files.
- "Cut your size" and "adult women" for Booties; the paper-saving and printer-driver advice;
  the overlap varying by printer; the four-way move pointer; grouping before moving pieces.
- What a few errors mean is our reading (Error #11, "Can't open file").

## Not from either: check if you can

- Where to get MSVBVM60 and MFC42 (Microsoft's VB6 and VC++ 6 runtimes) is general knowledge:
  `install.sh` copies the two DLLs from another program's folder instead.
- The download link is the one in `info.json`; it was not fetched again.

## Not tried

- Real Windows: the right-click crash, the no-printer crash and the blank pictures on paper may
  be wine's doing.
- A PDF reader for Help and Sewing Inst.; a browser for the web links.
- Printer driver Properties, custom or banner paper, other drivers; measuring a printed sheet.
- Moving a grouped piece on the print screen; a rotated and mirrored picture; open pictures
  from another folder or drive.
- cm lists for the widths of Evening Wrap, Tunic, Apron, Shawl and Cape and the yoga diameter
  (left blank or marked in the guide's table).
- Every setting's effect on every style at more than one raised value.

## Seen only once: retry these

- Diameter 10 and up turning the ear muff headbands inside out (one file, at 20).
- With the box emptied, the last value used (seen with Around Head).
- Zoom All after Zoom Out once showed a smaller view than on entry; a second click was full size.
- The `Error #11` box for the web link.

## A thing that happened

In stage 1, one click on **Help** made wine start the computer's own Chrome, with its real
profile, on the hidden display (it had no network). It was closed at once. Since then the
scripts in `tools/` switch `winebrowser` off and give wine an empty HOME. Keep that.
