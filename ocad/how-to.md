# OCAD 6: how to work it

OCAD is a Windows program for drawing maps, by Hans Steinegger Software, later OCAD AG. We used version 6.10. The guide for users is `docs/ocad.md` in oldcad. This page has what somebody needs to run it again or to film it.

- We tried everything here on the real program, except lines marked **[read only]**.
- Places on the screen are pixels in our display, with 0,0 at the top left.
- Pictures are in `pictures/`, the feature table is `features.md`, sizes and times are in `size.md`, our maps are in `drawings/` and the scripts in `tools/`.

## 1. Terms

- The About window says "Version 6.10, Copyright 1996 Hans Steinegger Software, Free Full Version, License no. 100". The number is in the download itself. We typed no key.
- The maker's page called it "Free Full Version" too. The licence text allows installing it on one computer.
- Nothing was switched off in anything that we tried.

Where it came from: `https://web.archive.org/web/20031204070506/http://www.ocad.com:80/bin/ocad6en.exe`, 891,904 bytes, sha256 `50dc92acaebd71305adc58cf6b2999ae9bd0c86e27d7310d173964912da85069`. The program file is from August 2002.

The maker also described the file format: `https://web.archive.org/web/20031218022016id_/http://www.ocad.com:80/docs/format8.txt`.

## 2. The setup we used

- Wine 11 in a box of its own without a network, on a hidden display, with a Wine desktop of 1024x768. `tools/sand` and `tools/start` do that.
- Run `ocad6en.exe` once to install it, then `c:\ocad6\ocad.exe`.
- `FEWFONTS=1` gives Wine only a few fonts, so the font lists are short.
- `tools/m` works the mouse and keyboard, `o` does that from another machine and brings a picture back, `nap` and `wake` freeze the program between jobs, `stop` ends it.
- `t NAME` draws one of our test maps from `draw.py`, `eps NAME` opens a map and prints it to EPS, `dx NAME mm` exports a DXF, and `ocd.py FILE` lists a map.
- `mk` with `syms.py` makes our symbols in the program.

## 3. The screen

Maximised, at 4X: the middle of the map (0,0) is at 444,431, and 1 mm is 12.5 pixels. y goes up.

| Thing | Maximised | Stretched, for filming |
|---|---|---|
| Middle of the map | 444,431 | 444,418 |
| Tools, y | 81 | 83 |
| First symbol | 905,107 | 901,109 |
| Next symbol | +23 to the right, 5 in a row, +23 down | the same |
| Menu bar, y | 59 | 61 |

Tools, x when stretched: whole object 508, points 534, curve 566, ellipse 591, circle 616, rectangular 640, straight 667, freehand 690, scissors 483. The buttons are named in `pictures/buttons.png`.

Menus, x when stretched: File 18, Edit 50, View 85, Symbol 127, Extras 172, Options 218, Help 261.

## 4. Things that go wrong

**Menus with the mouse.** This is a fault under Wine. After a click on the map, a click on a menu opens nothing. Changing the size of the window by two pixels at its corner brings the mouse back, until the next click on the map. In a maximised window the mouse never opened a menu. `Alt` and the letter always works, but that menu opens at the left edge of the window and not under its name. `pictures/` shows them like that.

For a film: don't maximise the window. Stretch it over the desktop. Before each menu, drag its lower right corner by two pixels, cut that out, and click the menu.

**The F keys.** F5 and Shift+F8 did nothing. F3 and F4, sent by our tool, came out as `Alt+F4`, and the program asked whether to save. Use the menus.

**Redraw.** A new object is painted over everything else, so a crossing looks wrong and hatching or fences leave marks. `Alt+V`, then `R` puts it right. Do this after each group of objects.

**Freehand.** Click, move with no button, click. If the button is held, the line is straight. With smoothing on, one straight piece like that ended in "Range check error".

**Points.** A point symbol does nothing while one of the two arrows is on.

**The save question.** New and Open ask "Save?" if the map was changed. Printing counts as a change. `fresh` in `tools/m` answers it.

**Save as.** The name field sometimes keeps the old name, and the new one is added to it. Press Home and Shift+End first.

**Fonts.** Arial is in the list once for each alphabet. The plain one is the seventh.

**Exit.** `Alt+F`, `X` leaves the program. Export is `Alt+F`, `E`.

**Print scale.** It stays at 10000 when the map has another scale. Type the map's scale, or the EPS has the wrong size.

**File Information** doesn't close with Escape. Use its button.

**Scan underneath.** Only BMP. Its full path goes into the map, so give it a plain one.

## 5. The two things that make it special

**Colours.** Symbol > Colors is a list, and the map is painted from the last row to the first. Our `crossing` and `crossing-moved` are the same three roads with two rows changed. In one the roads join, in the other the edges run across. In the practice piece, the grey pitches were hidden by the light green field. One click on Move up brought them out.

**Scissors on one edge.** Pick a road, take the scissors, and drag along one of its edges. That edge opens, and the fill and the other edge stay. It makes a side road or a gate. The help doesn't mention it.

## 6. Not tried

- Backup and restore on discs, GPS, printing on a real printer, separations for the four printing colours
- Stretch map, rotate map, move map, delete by symbol, change symbols, to curve by symbol, enlarge or reduce a symbol
- Load symbols from another map, and the table that gives symbols to DXF layers
- Join, automatic joining, continuing a line with Shift, following a line with Ctrl
- Turning or fitting a scan that lies underneath
- The maker's own symbol sets, except that we looked at the list
