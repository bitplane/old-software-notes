# STudent-CAD2 3.5d: how to work it

STudent-CAD2 is a German drafting program for the Atari ST, by Uwe Gohlke, dated 1988 to 1990. We used version 3.5d, unchanged, from the disc `Atari Forever 2`.

- Everything here was tried on the real program, except lines marked **[read only]**, which come from the texts on the disk.
- Positions on the screen are counted 640 across and 400 down from the top left.
- `features.md` has every command, `size.md` the counts and film length, `drawings/` our test drawings. The guide for users is `docs/student-cad2.md` in oldcad.

## 1. Terms

- `LIESMICH.DOC`: may be copied freely, and that file has to go along unchanged. Selling it or advertising with it needs the author's leave. A gift of more than 15 DM is asked for, and brought a printed manual of 30 pages. The information box is to be left as it is.
- No key, no limit. The grey menu lines are unfinished, not locked, as far as one can tell.
- The libraries of German standard symbols are the maker's. None of them are in our drawings.

## 2. Setting up

Hatari with EmuTOS 1.3 (1024 KB, free), black and white, a folder as drive C:. Scripts are in `tools/`.

| Do this | What happens |
|---|---|
| `tools/up` | starts the hidden display |
| `tools/re` | starts the Atari afresh, with the program and its file box |
| `tools/bg NAME...` | runs the scripts `d_NAME.py`, each after a fresh start, and fetches drawings and pictures |
| `tools/stop all` | stops both, by their ids |

- With a floppy in the drive the program doesn't start by itself. Open C: and double-click `CAD2.PRG`.
- The emulated mouse needs time: about half a second between pressing and dragging, and over a second after a box opens. Faster clicks get lost.

## 3. The screen

- Menus, title with the full name of the file, then the information line: X, Y in units of 0.01 mm, x, y in dots, "Opt", the mode (Hand or Zeichnen), "Mac" and the macro that one is in, then Dl, Dx, Dy of the last shape and dl, dx, dy from there to the pointer.
- At factor 1.0 a dot is 10 units, and the window shows 6180 by 3170. At full page width a dot is 40 units.
- An empty place for the double-click is needed to get the tools. In a full window, zoom out first, or hold Alternate and click.

## 4. How it works

1. Space changes from Hand to Zeichnen and back. The program goes back to Hand by itself only after a text.
2. Press, drag, let go, then double-click. A single click in between changes from moving the shape (open cross) to sizing it (thin cross).
3. The last shape stays marked. Click an empty place before changing a setting.
4. The click that closes a box can reach the drawing behind it and mark something there. Click an empty place afterwards.
5. Settings stay until the program ends. Raster, unit and scale belong to each open drawing.
6. Control and S does nothing in Zeichnen.
7. **A click marks the oldest shape whose box is under the pointer.** Boxes of arcs are those of the whole circle. Tried with a small box in a big one, both ways round. In our first shed the wall got into the socket that way, and a macro stayed empty because Shift and a second click had hit the same arc again.
8. Zoom > Teil only works from the whole page (Seite). The line says "Teilaus." and waits for one click, which becomes the upper left corner. It goes to the last factor chosen. From another view it did nothing, five times.
9. A bigger zoom factor shows more. A dot is 10 units at 1.0, 30 at 3.0, 4 at 0.4. Changing it keeps the upper left corner.
10. The grid is rounded to whole dots of the screen, and counted from the corner of the view. When a step is a single dot, a corner creeps up and to the left for as long as the button is held: at factor 3 with a 3 cm grid, by 12 cm after a moment and by 39 cm after 2 seconds. With 15 cm, 5 dots, it was exact.
11. Hidden macros still catch clicks, and nothing shows it. Tried with a hidden row of tables: a new box in the same place couldn't be picked.
12. A macro is picked over one of its parts, not in the gaps between them.
13. After dialogs and moves there are remains on the screen. Control and X, whole page, cleans up.

## 5. Tools box

| Row | Tools |
|---|---|
| Top | rectangle, rectangle with round corners, circle, ellipse, slice of a circle, slice of an ellipse. These can be filled |
| Middle | arc, arc of an ellipse, line, joined-up lines (can't be chosen), an empty place, text |
| Bottom | rectangle, rectangle with round corners, circle, ellipse, without filling |

## 6. Saving, and what goes wrong

**"Fehler beim Schreiben! Diskette voll?"** and a file of 0 bytes come from Control and S when the whole name in the title, drive and ending included, has an even number of characters.

| Saved | Not saved |
|---|---|
| `C:\ABCD.ZEI`, `C:\ABCDEFGH.ZEI`, `C:\WANDEL\ABC.ZEI`, and all our drawings of 4 and 6 letters | `C:\A.ZEI`, `ABC`, `ABCDE`, `ABCDEFG`, `LISTE`, `BOGEN`, `EINHM`, `RESTB`, `C:\WANDEL\ABCD.ZEI` |

- Loading a macro before saving cures it (`MACLOAD`, `ABCDE`). Opening that box and cancelling doesn't.
- Macro > Sichern works with every name. Mark all first.
- "Sichern als" follows the same rule: `ALSB` and `ALSDEF` were saved, `ALSCD` and three names of 3 letters weren't. The title keeps the old name afterwards, so the next Sichern goes to the old file.
- The same on a floppy image. Only seen with EmuTOS, so it may be the pair of them and not the program alone.

- The version before is kept as `.BAK`.
- "Laden" with a name that isn't there starts a new drawing. The ending isn't added, so type it.
- Opening a name that exists adds nothing and asks nothing: you draw on in the old file.
- **A fifth drawing** ends in "Panic: Bus Error" and the desktop, twice out of two times.

## 7. Printing

- Extra > Photo > Drucker. The question "Kein Papier verschwenden!" has ABBRUCH (no) as the thick button, so Return cancels.
- It sends the screen to a Taxan KP-810 or Epson: 160 strips of 1600 dots, about 169 by 223 mm, turned a quarter. Dots are doubled, not drawn finer. `tools/prn2png.py` draws such a file.
- Frames round marked shapes are printed too. Click an empty place first.
- The window stays blank afterwards until the next click.

## 8. Found while filming the hall

- A click takes the oldest shape under the pointer. Draw small things first and the big ones that hold them last.
- A grid step of one pixel is no use: a corner creeps while the button is held. Zoom in until a step is five pixels or more.
- A copy lands 50 pixels to the right and 50 down, and the original stays marked too. Click an empty place, then the copy, and drag it.
- Letters keep their size on the screen at every zoom. Place them at the zoom you want to look at.
- The program opens a drawing in the full view and draws for a while. A command given before it's done gets lost, so wait for a still screen.
- Zoom > Faktor 0.6, Seite, Teil and a click goes close to a place. Faktor 3, Seite, Teil goes back out.
- A part of a macro can be saved as a file by itself: mark the macro, Zeigen <, mark the part, Macro > Sichern.
