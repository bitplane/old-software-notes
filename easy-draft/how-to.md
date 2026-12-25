# Easy Draft (freeware version): how to work it

A small flat drawing program for DOS, for decks, framing and house plans. We used it unchanged, from `cad109.zip` (99,482 bytes, sha256 `d4a9ae0a35e8`), DiscMaster item 6432, `CAD Tools.iso/programs/`.

- Everything here was tried on the real program, except lines marked **[read only]**, which come from its manual.
- Positions are the program's own screen dots, 640 by 480, with 0,0 at the top left.
- The feature table is `features.md`, counts and film length are in `size.md`, our test drawings are in `drawings/`.
- The guide, `docs/easy-draft.md` in oldcad, has the commands one by one and the traps for users. Here is what it leaves out.

## 1. Version and terms

- `EDRAFT.DOC` says version 2.6. The title screen says "EASY DRAFT FREEWARE VERSION 2.8". `EDRAFT.EXE` is dated 10 November 1993.
- The manual: "You may copy and distribute the Freeware version of this program." The title screen: "Feel free to post this program on bulletin board systems."
- The registered version cost $10, "with all functions intact and an expanded object library" **[read only]**.
- Refused in the freeware: Save Object, Hi Res Printout, Hi Res Printout With Shading. We left it at that.
- The title screen, the notice on leaving, and the end of the manual show the author's name and address. Keep them out of pictures.

## 2. Setting up

1. Unpack the zip into a folder of its own, with everything: the program, the manual, `DRAW.DAT`, `OBJL.DAT`, `OBJ*` and `TX*`. Type `EDRAFT` there.
2. For more room in the list, a second folder can have a `DRAW.DAT` with a single entry and that one drawing. It must not be empty.
3. The title goes away by itself after some seconds.
4. New Drawing first, always.

`tools/boot.sh` starts it on a hidden display, `tools/edlib.py` works it.

## 3. The screen

- Line 1, y 0 to 15: X POS and Y POS from the last point. With Distance on: distance and angle.
- Line 2: name of the drawing / name of the object, or MAIN DRAWING.
- Line 3: PEN, STRAIGHT LINES, CONNECTED.
- The options list shows one name at a time, at the top right, dark blue on black and hard to read. Each of the 22 takes 12 dots of mouse height, CHANGE COLOR at the top of the screen, ZOOM OUT at y 252 to 263.
- Menus are in text mode, blue on grey over brown. The mouse moves a bar, 8 dots or so for each line.
- Lists of drawings and objects have more than one page, with MORE at the end.

## 4. The mouse

- A press of 0.25 seconds always counted. Shorter ones sometimes got lost.
- After Paint, Erase and Zoom, 0.25 seconds can count as two clicks. 0.12 was right there.
- Both buttons choose in the options list and in the menus. Escape does nothing in menus or in Help.
- In Help each topic has MORE and QUIT. MORE goes on through the manual.
- Letters typed faster than about three a second get lost in Text.

## 5. Settings, measured

| Setting | Result |
|---|---|
| Original | 16 dots to a foot |
| 1/8 in = 1 ft | 12.6 dots to a foot |
| 1/4 in = 1 ft | 25.2 dots to a foot |
| Zoom speed 1, 5, 9 | each step shows it at 95, 84, about 75 % |
| Pan speed 5 | 200 dots a step |

"1. ZOOM IN" in the zoom speed setting zoomed out too, at speeds 1 and 5.

## 6. What went wrong in the practice pieces

**A deck, drawn zoomed in, 198 seconds** (`practice-deck-slipped.png`, DW17). Zooming in on the empty sheet put the drawing 20 feet to the right and 15 feet down in the file. The first post was an object and got three copies, each a menu and a redraw. They landed 13 to 19 dots too low and out of line. The joists were drawn in one go and were fine, but slid when the picture was redrawn later. It can't be mended, only drawn again.

**A floor frame, not zoomed, 179 seconds** (`practice-floor-quarter-scale.png`, DW18). What we did differently:

- All 11 joists without a menu in between, up and down in turns, so that each move is short and level.
- Posts drawn as squares with Connected and Straight, not copied.
- A double click on a known place after each menu. It leaves a dot, but the next line is measured from the right place.

The frame is exactly 24 by 16 feet in the file. The beam, the posts and the steps are 1 or 2 dots off. Four stray dots are left from the double clicks. It's the way to work in this program.

**The stage in the film** (`stage`, DW20). Nothing slipped by more than a dot here:

- A wider or narrower sheet comes from a sample: load it, New Drawing, and save under a new name. FRAMING DEMO is 20 feet wide, so 1 dot is 3/8 inch.
- Only level and upright moves inside an object, also with the pen off. Going across and down at once put nine boards 8 dots out.
- The first line of an object loses its second edge at the next redraw, so it's a dot.
- On this sheet copies landed 2 dots left of the click, each time.
- After Undo the pen is 1 dot higher.
- With more than nine drawings the list has a second page, under MORE...

## 7. Errors we made happen

- Saving with `DRAW.DAT` missing or empty: "File not found" or "Input past end of file", in module TTX2, and back to DOS.
- Help without `EDRAFT.DOC`: "File not found in module TTX2", back to DOS.
- 21st drawing in the list: saved as `DW`, not listed, no message.
- `DRAW.DAT` made shorter by hand: the next save took the number of a drawing that still existed.

## 8. Not tried

Real printing (the CGA picture appeared, but nothing goes to the printer without GRAPHICS), the registered version, erasing across an object, objects in inches.
