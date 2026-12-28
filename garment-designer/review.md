# Garment Designer: what the guide rests on

`../guide.md` is written about the program only, so the sorting is here. The detail behind each
point is in `explored.md` (groups A-K, then the stage 6 checks); the running notes are in
`how-to.md`.

## How it was run

The 2.1.2 demo (and, for differences, the 1.1b2 demo of 2002) under Wine 11 on Linux, in a
1024x768 Wine desktop on a hidden X display (:2500), private Wine prefix without a Z: drive, no
network, `winebrowser.exe=d`, and a pretend PostScript printer on FILE: (Letter portrait). No
Windows, no Mac, no real printer. `explored.md` pictures are in `~/work/garment-designer/shots/`.

Title date: the demo's files are dated January 2006 and it was downloaded from a capture of April
2006; the About box says "2.1.2 © 1995-2005".

## Tried in the program

- Every style list for Top, Dress, Bottom (skirt and pants) and Top Plus Bottom, and what each
  choice draws (mostly with Standard Misses 6).
- Selecting, moving, arrow nudges, Undo, symmetry (button, Mirrored, Give/Take, S key), piece keys.
- Every Options, Additions, Extras, Generate and Display command that the demo allows.
- Sloper dialogs, value checks, Custom Sizes saved and reopened after a restart (`../testdata/`).
- Opening renamed copies of the maker's own Defaults file as `.gds` and `.gst`.
- The GS000000 decoding (`format.md`).
- The 2002 demo: starts, menus seen or read from the program file, style lists read.

## Only from the help, the readme or the program file

The demo blocks these, so nothing about them was seen:

- Saving, Save As, Revert to Saved, what a saved document holds, the "save changes?" question.
- Page Setup, Print, crop marks and page numbers on paper, which things print (grid yes, yellow
  no), saving reports as text.
- Copy to the clipboard and the Stitch Painter import.
- Gauge/Sett/Count submenu (Per Inch, Per 10 cm, 40/60, 30/40, 20/30) and the sewer's 8 x 8 tip.
- That Edit New Document Defaults > Save works, and the list of what it keeps.
- The full program's sizes, default size (Misses 10), price, Style Sets, printed manual.

Also from the help, stated in the guide mostly with "the help says":

- How to take each measurement, fit testing, what unequal measurements do to a pattern, the
  double underarm line.
- Design advice: yokes, princess seams, facings for the tailored collar, collar families, cuffs,
  edging flare on necklines, extension and band widths, seam allowance tip, order of additions.
- "Full Fashioned" for Set Sleeve to Match Shoulder Slope (no such style is in the demo).
- The maker's system requirements.

## Not tried

- A real `.gds` or `.gst` document: neither demo has one. The document part of `format.md` rests
  on the two Defaults files.
- The Macintosh demo.
- Every style combination. Sleeve shapes, lengths and combos were tried on the default body, not
  on every neck, dress or size.
- Extras on dresses; cuffs with attached or raglan sleeves; edging strips dragged.
- Bands turned in the band graphics window; sideways charts read right through.
- Printer paper other than Letter; landscape.
- The 2002 demo's Options, Additions, Generate and Display commands one by one. The guide only
  lists what it lacks.

## Seen once or uncertain

- S-key override: does not always take (3 of 6 plain, 6 of 8 with key repeat, 1 of 3 with a box).
  On real Windows it may be reliable.
- The advice "after a question box you may have to click the window" comes from one time, under Wine.
- Zero point moving the shaping chart: once, one piece.
- Average Left/Right: once, shoulder depth only.
- "Requires 4" for a centre-seamed neck edging, the pointed yoke of Yoke2 and similar picture
  descriptions: looked at once.
- Window > Arrange Icons shows nothing under Wine.
- The page counts (18, 6, 3) depend on the printer and paper.
- The measurement fields BSW, AIW, BDW in the files are unexplained.

## For a reviewer to retry

1. On real Windows: the S key, the message box behind the window, repainting, whether the help
   opens blank (the guide puts those last three down to Wine, untested elsewhere).
2. Top length below the armhole ("unexpected error") and grid spacing 0.
3. A few style-table rows against the screen, especially sleeve Armhole/Shape choices.
4. If a full copy turns up: saving, printing, gauge, New Document Defaults, and a real `.gds` for
   the file format.
