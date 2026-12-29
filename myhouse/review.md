# Review notes, myHouse 9.0 demo guide (29 December 2026)

## Tried in the program
The first-house walkthrough in a freshly started program (walls, door, window, area, horizontal dimension, roof, outside 3D view): every step worked; the roof step was reworded (outline follows at once, L-shaped by default). The window in step 4, the door and walls were also used for the two bills. Claims checked: Save as refused; Quit asks nothing; Nomenclature writes .xls; 3D with only UseEGL=N; keyboard mode not left by Esc; film refusal; DXF scale/placement/mirroring; crash on TEXT with STYLE; POLYLINE warning; areas box.

## From the help or manuals only (marked in the guide)
Typed coordinates and F3/F4/F5, polygon/curved walls, Edition > Mur, railings, chimney/dormer/superstructure, landing, photo and bitmap objects, inside view dialog, camera properties, film playing, printing, export, terrain, automatic roof, modeller tools.

## Named from menus or dialogs, not used
Edition > Fenêtre and Porte items, Refresh room shaped object areas, slab holes, most Valeurs par défaut boxes, Ortho, Extension de frontière, Générer des murs, Fenêtre menu, zoom commands other than Ctrl+E / Ctrl+D (keypad Ctrl+Zoom - sent by xdotool did nothing), 3D options entries, Ouvrir with .prj/.g2d (none available), Index d'aide, ORDER, the .xls not opened in a spreadsheet (strings read only).

## Seen once, retry
- 3D toolbar: buttons have no captions; the order in the guide is from one pass of clicks (second projection, the two wireframe buttons, brush buttons).
- Which of the Wine settings cures 3D: black without any (first session), works with UseEGL=N and Xvfb +extension GLX.
- Keyboard mode left by clicking its button.
- DXF arc and mirroring (one import at scale 1). Circle: no import seen, but a header size 2.02 m in test9 suggests its centre is read.
- "Edition" Ctrl+C / Ctrl+V: pressed once, the pasted copy was not clearly confirmed.
- New > Maison after opening HOUSE1 left small blue marks in the corner of the new plan.

## Open
Automatic dimension never completed (click wall, Enter gives "Sélectionnez le(s) mur(s)", next clicks return to the first prompt). Vue interne opened no view after two clicks. Slab (Dalle automatique) not visible in the plan, so not confirmed. Terrain modeller did not open from its button.
