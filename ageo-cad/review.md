# AGeo-CAD 0.78b: review notes (29 December 2026)

## Tried in the program
Add, erase, edit, move point; UNDO; New, Save, Load, Quit, About; Interpolation; Theme Chart (Contour; Col.+Cont.
with Save IFF); Isometric; Topo.Profile; Select distance, area, point; Cut, Copy, Paste, Erase (no effect);
Add Element with two groups, Define Group; Catalog and Layer button (nothing); imports Ascii, Binary, Colour Ilbm,
Ilbm Map (Vista only to the requester); all five exports; Save as GDEM, GDSM; Program (window only), Project,
Printer (window), Scale (window), Statistics; zoom; Print.
The guide's first job was followed in a fresh start: five points, save, Interpolation, contour chart, quit,
start again, load. It worked; the guide was then corrected for ADD Point staying on.

## Second pass (29 Dec, pictures: work folder proof/s01..s21.png)
Seen working: Add Marker (2), Add Drill hole with one sample, both saved and reloaded after a restart
(testdata/markers*.Taq, drill-hole.Taq; format.md, taq.py); Item Colours (AutoCAD set, Points to red); Windows
Rullers and Grid; Colour chart at 0 Deg, Fit Window; Underground log index; Program settings toggles; Profile window;
a save straight after Interpolation (no "Save failed").
Seen again: Statistics "Not Implemented yet"; Cut leaves the points; screen-mode Cancel garbles preview boxes (twice).
Seen once: Colour + 90 Deg + 50% + slider ends the program (empty System Request); Select Element only shows 0.000 Mts;
Toolbar/Zoom/Scale entries close nothing; Sub Aerial known only by Amiga+2 opening "Model Aspect"; F1 then a click on
the Catalog button showed nothing (the Help key itself and F1 + a menu item not tried; guide left as the manual has it).

## In the guide from the manual or the program's own texts only
Help/F1, User DEFined view, what the Catalog should show, Clear Buffer, meaning of angles, 640x300 advice, stack of
toolbar buttons, Quit freeing the clipboard, the Encosta quick start, Erasor's 2 pixels, printing on a Seikosha.

## Not tried
User DEFined; Optimized chart; angles and sizes one at a time; contour charts with a moved slider; Save IFF and Print
buttons of the chart and 3D views (Theme chart Save IFF was done in the first pass); changing any Profile option or its
OPTIONS button; Tunneling; Roads; Clear Buffer; Edit/Apagar and Simbologia in the log; a second sample (so the log's
layout for several samples is unknown); Program settings SAVE's effect after a restart; completing a Vista import.

## Seen only once, still to retry
Catalog / Layer button show nothing (the one retry was blocked by the open log index window, so it does not count);
Binary import's wrong result; Ilbm Map and Colour Ilbm import; Ascii import "Not Implemented yet"; which action writes
`Ram:Ageo-CAD.eps`; "Save failed".
