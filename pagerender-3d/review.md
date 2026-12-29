# PageRender3D guide: what rests on what

## Followed as written, in a freshly started program
The guide's first job, steps 1-10 (draw, depth, paint, rotate, move, `save work as Page3D:block`,
`save iff as Page3D:blockpic`, Quit, restart, `load Page3D:block`): worked. The first draft saved without a path;
that failed on reload (`Can't open "RAM:block"`) and the guide was corrected and the job run again.

## Other claims checked while writing
pyramid example loads (5 facets, four sides seen from above); `drawer Page3D:`; reloading a saved picture;
`move to 0 0 0`, `move to front`; `record to` / `record off`; `{ }*N` with the buttons; arrow buttons after
go/look/move/gord; Move menu items typing `move ctr|obs|light|csys`; Er panel; `print` prompt.

## Tried
All 28 buttons; paint and erase panels; Lib figures, letters, numbers; Object Editor facet subdivide;
Cylindrical; ShowANIM (typed, `-l`); plus everything marked [x] in `explored.md` from the first session.

## From the ReadMe files, the program's strings or command names only
Printing and printer settings; X-Specs; Genlock effect; DualScreen; BitPlanes limits; overscan sizes; page
dimensions and positions; Default; Setlace; Amiga Dos items; function keys; Edit/Delete file and script; Erase
Facets and Off Facets; View Point, Gord Origin, Look; Coord System items; View 45 Degree; SubDv OBJ and CSys in
the editor; most file commands (`copy`, `rename`, ...), `title wait pause scroll pointer wbench newcli run`;
variables' functions other than sqrt; script comments `^`; `showanim -c`; Move Pt.

## Not tried
The above, plus: starting from the real floppy or from Workbench; `Page3D_68881`; loading a picture from the
requester; Lib > Disk:Drawer; Merge > Pick Object; `work NAME`.

## Seen only once / worth a retry
- Move Pt: `OKAY` but no change in the saved file. The guide says it moves points (program text).
- F keys did nothing here (F1, F5, F6, shift+F6). Possibly the emulation or how keys were sent.
- Pk OBJ painted nothing on the one try (one object in memory).
- `rotate z` of a drawn shape turning about the page centre: seen once on screen, consistent with its `center`.
- The `{ }` second press: `}` itself was not photographed; the group ran twice (once).
- The setup-load colour glitch, `ray` time and `No Can Do` are from the first session.

## Reader
`tools/readfacet.py` over `testdata/facet` and `testdata/hand`: 60 lines of output, no errors.
