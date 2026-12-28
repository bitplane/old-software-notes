# Review notes for guide.md

## How it was run

See `how-to.md`. Version 4 and 4 Deluxe demos: Wine 11.0, own prefix without Z:, offline
(`unshare --net`), hidden Xvfb :2530 with openbox, PostScript printer to a file. Jackets
and Children demos: Windows 3.1 in DOSBox-X 2026.01.02 (`svga_s3`, 32 MB, 800x600).
`winebrowser.exe=d` was added to the scripts and the prefix only near the end; until then
the prefix could have passed a link to the real browser. Only WinHelp buttons were clicked,
no web link, and no browser process tied to this job was found.

Item-by-item record with screenshot names: `explored.md`.

## Tried in the programs

Every menu command, pattern-window choice and dialog the demos allow, in all four
programs, except as listed below. Measurement files were saved, reloaded after a restart
and compared (`.mes`, `.wfs`, `.chl`); settings files likewise; drawing tools one by one;
print-outs of every pattern the demos print.

Settled at write-up:

- The "14 %" viewing scale: the Preferences box reads `pp4.cfg` from the current folder; a
  folder with no such file shows 14 %. Shipped file: 625 / 1 / 6 (10 %).
- Metric switched from the menu, then OK in Preferences: goes back to inches.
- Slopers has 38 choices, not 42. Straight leg has Cuff greyed.
- Plain version 4 has Interactive Measurements (no Draw); its Stretch Pants allows Back and
  Front Elastic; its Blouses and Shirts have no Show Collar.
- Waistband Width accepts 0 to 5. The demo's print-out has no waistband whatever is ticked.
- Draw from Interactive Measurements opens the piece without seam allowance.
- Pan double-click centres the drawing. Rotate: drag down is clockwise.
- Help buttons in Shirts, Slopers and Pants open the Contents page.
- Jackets "Invalid view handle" on Delete after rename and save: reproduced; a restart cures it.
- Jackets, Skirt and Pants box: its Help button says "Cannot open Help file." (2 of 2).
- Children: Print Bias Binding froze a freshly started program 3 times of 3; with a pattern
  window opened earlier it only did nothing (twice). `explored.md` K says simply "freezes".
- Children: the Height field shows the seat hint even after clicking away and back.

## From help, resources or program strings only

- How each body measurement is taken (help text and its pictures) and "Before you start".
- All the "Measurement problems" messages except the body width one.
- Taping method for version 4; the Jackets page layouts (read off the help's grid pictures);
  the Children's taping order.
- Full program: drawing File menu (New, Open, Save, Export as CAD with `PP3DXF.exe`, Print),
  print-drawing box, Jackets DXF buttons, T-shirt size list.
- Jackets alterations being printed and reset on changing pattern.
- "75% of children" fit a standard size (the guide says about three in four).
- Curtis as the drafting source (the help text names Personal Patterns 3+).

## Not tried

- The full versions, so no DXF, no opened `.ptn`, no Jackets or Children pattern print-outs.
- A real Personal Patterns 3 group file.
- A paper printer; real Windows (9x or later) for the 32-bit installers.
- Plain version 4: the Startup Screen's Begin new, Help and Exit buttons.
- Jackets: OK in the Alterations box; overwriting a text file; Yes at "Save them before
  continuing?".
- Children: Yes at "measurements are incomplete"; the V-line tick in the resources never
  appeared.
- The `.txt` reports have no picture: the program cannot read them back.

## Weak or seen only once or twice

- Keyboard shortcuts: the exe has an accelerator table (Ctrl with numpad and function
  keys). Ctrl+F1, F4, F9, numpad . and 1, N, L, S, A, X did nothing through xdotool on a
  hidden display; a real keyboard might differ. Alt+F opening no menu may be the window
  manager.
- Print Setup needing a second OK (twice): possibly only Wine.
- Plain version 4 sloper pages without labels: possibly only the Wine printer driver.
- Plain version 4 Blouses "names.txt is missing" after saving elsewhere (twice, explore).
- Turtle neck Drop tail preview showing a pocket square (three times).

## Worth retrying

1. Keyboard shortcuts on a real keyboard.
2. Children bias binding: whether the freeze depends on what was opened before.
3. The plain demo's `names.txt` trap.
4. The measuring table against the help pictures, by someone who sews.
