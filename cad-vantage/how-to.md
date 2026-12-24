# CAD Vantage 1.00: how to work it

CAD Vantage 1.00 (Gamma Software, October 1992) is a 16-bit Windows 3.1 program for flat drawings. This is the unregistered shareware version, used unchanged. The guide for users is `docs/cad-vantage.md` in `oldcad`. This page has the rest: the setup, the screen positions and the traps for whoever films it.

Everything here was tried, except lines marked **[read only]**, which come from its manual.

## 1. Where it came from, and its terms

- `cadv100.zip` from "So Much for Windows and OS/2" (1994), on DiscMaster, item 9334. 145,965 bytes.
- 86 copies on DiscMaster have the same 237.5 KB `CADV.EXE`. No newer version turned up there or on archive.org.
- Free to try, and complete copies may be passed on. Keep using it and you should pay $25. Commercial users had 30 days. There's no time lock. The paid version only drops the shareware notices **[read only]**.
- The archive has the program, a help file, one sample drawing and a manual of about 50 pages in `MANUAL.TXT`. The manual is good.

## 2. Setting it up under Wine

Wine only, no Windows. The scripts are in `tools/`.

| Trouble | What it needs |
|---|---|
| Edit > Select ends the program (EXCEPTION_FLT_UNDERFLOW) as soon as some shape lies outside the box | Wine's `win87em.dll16` lets one kind of maths fault through that it has no answer to. `tools/fix-wine-win87em.py` makes a private copy of Wine's file with two constants changed. CAD Vantage isn't changed |
| The Save As window sometimes never shows, and the program hangs | Wine 11.0 (built only for 64-bit systems) did this after 7, 8, 10, 11 and 35 windows in five tests. WineHQ's 32-bit Wine 9.0, unpacked into the work folder, did 100 without a hang. Use that. It had the changed `win87em.dll16` from the start, so I don't know if it needs it |
| Wine 9 finds no fonts | it needs 32-bit freetype, fontconfig and a few X libraries. They were unpacked into the work folder too, from Ubuntu's packages |
| It should never touch the real desktop, the network or the home folder | `tools/env.sh` runs it in a `bwrap` box on hidden display :241 |

| Do this | What happens |
|---|---|
| `tools/boot.sh` (on EMU_HOST) | starts the display, and makes the Wine folder the first time |
| `tools/restart` (here) | starts the program, and fetches a picture of the letter that its notice asks for |
| `tools/go NAMES < script.py` | runs a script there with `cv.py` loaded, then fetches those pictures |
| `tools/stop.sh all` | ends the program, its Wine and the display |

The program starts in about 5 seconds, or 9 the first time. It uses no processor time when it's idle.

**The letter.** The notice asks for a capital letter from A to D, another one each time. Read it from the picture and type it: `x('type','B')` after a click on the box at 50,466.

## 3. The screen

- It opens as a 768x576 window at the top left. Double click the title to fill the screen. Everything still works, but the menus are 4 pixels higher.
- White drawing area, a bright blue-green panel at the right (X, Y, memory, snap, number of fonts, UNREGISTERED VERSION), and a prompt of three lines at the bottom.
- `pictures/screen.png`, `menus.png`, `option-boxes.png` and `edit-boxes.png` show all of it.

Small window: x on the screen is 5 + 4.84 X, and y is 532 - 4.83 Y. Full screen at 1024x768: x is 1 + 6.81 X, and y is 729 - 6.81 Y. One pixel is 0.2 or 0.15 units.

## 4. Commands

46 menu entries, all in `features.md`. Every one was tried, and only Plot failed, for want of a printer.

- The coordinate box is always in the same place. Right click, X, Tab, Y, Return. The old value isn't selected, so press Home and Shift+End first. A film can do it by double clicking the field, but I haven't timed that.
- The Color, Line Type, Point Type, Justification and Change boxes don't take arrow keys well. Click in them. `cv.py` has the places of all their buttons (`RAD`, `OKB`, `CHG`).
- The font box works by typing: name, Tab, style, Tab, size, Alt+U for underline, Alt+K for strikeout, Alt+C for the colour list, Return.
- Commands started from the keyboard are quick and don't cover the drawing.

## 5. Traps met while practising

- **The font is forgotten after every save.** The text then says font -1 in the file and is drawn in the System font. Seen many times, with Save As and Ctrl+S.
- **Ctrl+S does nothing until the drawing has a name.** Save is grey in the File menu then. While a text was being placed, what I typed next went into the drawing as text. Use File > Save As the first time.
- Save As doesn't add `.dwg`. The name `compass` made a file without an ending.
- The snap reaches the same few pixels at any zoom. Clicks about 7 pixels from the point missed it, and clicks 2 or 3 pixels away didn't. My star was turned round the wrong middle by .8 units until I clicked closer.
- Don't let a box take the point that you snap to. It moves with the rest, and the next snap finds it in the new place.
- Text at the first plot scale (100) fills the sheet. Set 10 to 25 first.
- The arc wants start, centre, end, and goes anticlockwise. My first waves came out as three quarters of a circle. For a dip, start at the left. For a hump, start at the right.
- The Select box took the end of the hull along with the waves, because it takes whatever it crosses. Keep parts apart, or zoom in first.
- After a circle, the rubber band's last circle stays on the screen, and so do dots at first corners. View > Redraw clears them. Do it before each good shot. I don't know if real Windows leaves them too.
- Undo leaves white gaps where the old lines crossed others. Redraw.
- Each paste is one step for Undo.
- It asks "Save current drawing?" even when you've only picked something since the last save.
- Tab in the drawing starts a circle.
- F1 and F2 did nothing here. I don't know if real Windows does this.
- Text -30 degrees comes back as 330.
- A scale factor of -1 left the text as it was.

## 6. The practice pieces

| Piece | How | Time |
|---|---|---|
| `practice-clock` | typed coordinates. One hour mark copied and turned 11 times | 200 seconds, of which 119 for the 11 turns |
| `practice-boat` | the pointer only, with one End snap to close the hull. Two waves copied four times | 52 seconds to draw |

`pictures/clock-steps.png` shows the clock growing.

The film's piece is a pocket compass: `film-script.txt`, `film-steps.md`, `film-picture.png`, and its scripts in `tools/film/`. It's 202 objects and took 324 seconds to draw at hand speed. A point in the middle with Point snap makes each turned copy about 4.5 seconds instead of 10.8. Doing 5 degrees until there are six marks, then 30 once, then 60 five times, makes a dial of 84 marks in 11 turns.

## 7. Not tried

- Plotting, Reverse text angles, and Fit plot to page.
- The vector fonts Modern, Roman and Script, which Wine doesn't have.
- The memory settings on the command line (block size and number of blocks) **[read only]**.
- Two copies running with a paste from one to the other **[read only]**.
- The Register box, beyond seeing its button.
