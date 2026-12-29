# Review notes for guide.md (Malz++Kassner CAD 4.5 Economy)

## Tried in the program
- Walkthrough "A first drawing", start to finish, in a fresh session: P 4 rectangle, K 1 circle, R 2 Generierte Fläche with two reference points and right click, M 1 dimension (three clicks), X 1 text, Strg+S, Beenden, restart, Strg+O: everything there.
- Re-checked: W 1 move with Strg copies; Strg+Z undoes one copy at a time; Delete + Umsch+Q; Neu asks "Speichern?" and Nein gives an empty drawing; submenu hotkeys P, K, R, M, X, W.
- All menus and most submenus opened; their entries are copied from the screen.
- Earlier stages and this one: see explored.md (marked [x]).

## Only from the help or the program's own texts
Everything marked (help) in the guide; the trial limits (program's notice); registration; most settings dialogs; libraries; multiple copy and division; most dimension types; chamfer and inner fillet; area operations; snap modes other than end point and midpoint.

## Not tried
Printing (no printer in the Wine prefix), EMF/BMP/T4G import, T4G export, pens, scales and other sheet sizes, coordinate systems, grids (F3 showed nothing visible at start zoom), F5, F7, libraries (.t4l), tour and tutorial, converters.

## Seen only once, worth retrying
- F4 closing the program (two times in one earlier session; a later F4 did nothing).
- "Die Datei ... ist bereits vorhanden." on Strg+S after Speichern unter.
- Block > Einsetzen not ended by a right click; Strg+Z doing nothing right after it.
- "Kein Eintrag selektiert" in the text box with the preselected Arial (seen repeatedly in one session; an earlier session saved text without it). Probably Wine fonts.
- Neu right after a save, with nothing changed, left the drawing on screen once. The guide does not mention it.
- Zoom: only Übersicht run; keypad + from the script had no effect.
- Umsch+F12 and Umsch+F8 did nothing.

## Menu entries in the guide's "What Economy lacks"
Derived by comparing help topics with the menus on screen. Not every key-only or toolbar route was checked for the missing ones.

## Files
testdata: all .t4g parse with notes/tools/t4g.py (run over all, no errors). 20 and 21 were reopened after a restart (shots/). The block's rotation direction in the matrix is not settled (see format.md).
