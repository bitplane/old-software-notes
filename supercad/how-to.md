# SuperCAD: how it works

Raw notes from learning it. The clean guide is `docs/supercad.md` in oldcad, the file layout is in `format.md` beside the tools. Everything here was seen on the screen, except where it says "not tried".

## 1. The program

- `p_2015.zip`, 216,851 bytes, sha256 `a0f5674e1d118d11d1a6a5863f061dd8d186ac26b20c8e98eef66eb4327909d2`, from `Atari Forever 2.iso/serie_p/p_2015/` (DiscMaster item 10761). Folder SUPERCAD: `SUPERCAD.PRG` 140,037 bytes, `SUPERCAD.RSC` 3,438, and folders with one sample layer, two sample symbol files and one sample drawing, all about electronics. All dated 20 May 1989.
- The info box: "Public-Domain SUPERCAD", about four months of work, a small thanks of DM 30 for which there's a manual of about 15 pages, and a driver for 9-pin printers or plotters "from about October 1987" for DM 49. So the program is probably from 1987.
- No code, no lock. It ran with EmuTOS 1.3, black and white, 640 by 400, 8 MHz, 4 MB.
- With a folder as hard disk, the three folders had to be renamed with a dot at the end (`ZEICHN.`). On a floppy image that may not be needed (not tried).

## 2. The way of working

Command in the menu, then the button at the bottom. Examples: Bildebene bearbeiten, B1. Symboldatei laden, S1. Bildebenen anzeigen, B1, B2, B3.

A tool that's on blocks the menus. Click it again to put it away. The program itself never says so.

## 3. Things that cost us time

| What we saw | Why |
|---|---|
| Every second line missing | clicking a tool that's on turns it off |
| File name appears as a word in the drawing | the text tool was still on, so the menu didn't open |
| Clicks lost after a filled shape | the Atari is still filling. Wait until the screen is still |
| Last side of an outline missing | the right click came too soon after the last left click. Wait half a second |
| Arc goes wrong near the right edge | the angle is set by moving sideways, one dot is one degree. Without room for it, the pointer stops at the edge |
| Zeichnung speichern is grey | a second symbol file was loaded |
| Zeichnung laden is grey | there's something in memory |
| Bildebene laden: all buttons grey | all six layers are used |
| Symbols missing | their symbol file isn't loaded |
| A symbol isn't where we want it | it lands with its middle where we clicked on its page. Move it from there |
| A menu choice or a button does nothing | the program misses one now and then. Look whether it took before the next click, or the clicks after it move things |
| A scrap of the file box stays on the drawing | hide a layer and show it again |
| A copy is half a dot off | the copy button moves it by 30 units, 7.5 dots. Copy and move it zoomed in. Marks stay when you zoom |
| The program hangs when zooming in | a fill inside a dashed outline, type 5, under EmuTOS |
| File not saved | "Eine Datei mit diesem Namen ist schon vorhanden" waits for an answer |
| Whole sheet full of bricks | a gap in the outline, or one of its lines was deleted later. It shows at the next redraw |

## 4. Boxes

- Line box: click a type or an end. Click the line under the widths to go through 0.1, 0.3, 0.5, 0.7 mm. OK by mouse.
- Text box: click styles on and off. Height goes 4, 5, 6, 9, 1.5, 3 mm by clicks, direction 0, 90, 180, 270. Settings stay until changed.
- Pattern box: 4 columns of 9. First white, ninth black. A click closes it.
- Question boxes before deleting have "ja" as the thick button, so Return deletes. Beenden has "nein".
- Informationen zur Bildebene closes only by mouse.

## 5. Not tried, or not possible

- Liste Drucken in the symbol list hung the program with an emulated printer ready. Block Drucken did nothing.
- Choosing a place in Vollbild, more than one page of symbols, a third symbol file.
- Laufwerk einstellen showed an empty box with OK.
- F1, Help, Undo, Escape, Delete and the letter A did nothing on the sheet.
