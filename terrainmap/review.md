# TerrainMap 2.0 guide: what stands behind it

Run in wine 11 (own prefix without Z:, winebrowser off, no network). Shots were not kept.

## Tried in the writing stage
- The guide's walkthrough with FIRST.XYZ: typed points, TIN, contours (start 100, interval 2), labels, save TGC/TIN/CTO, exit, restart, File > Open.
- Retried: zero heights (with 0, 0.001 and negative heights); imported contours in CTO reload blank (twice, fresh program); Close All removes toolbars and status bar, New does not restore them.
- New: no extension added on Save (TGC, TIN, CTO typed as `FIRST` left one file, the CTO); silent overwrite; no question on Close or Exit; TGC of imported contours reloads visible; Fit then Zoom Out shows the whole model.
- Flap UL/UR/LR (saved and compared values), Smooth 5x5 and 15x15 (which rows stay), Voronoi, Contour To Grid, hidden line removal on HILL81.GRD, Contour colour and Contour Label colour, sample ELEV5040.XYZ at interval 1, shaded relief, slope dialog.
- The guide's contour and break line examples were imported as written. The grid example is GRID54.TXT.

## From the earlier stages (notes/explored.md), not repeated
Add Point, Waveform / Hemisphere / Spiral, Random 10,000, Benchmarks box, Move, Zoom By Region, linear profile, area and volume boxes, the refused exports, print, Cascade, Icons, Help items, Load/Save of each type.

## Only from the program's own texts
VOR file type; Grid Export Method box; the 1,000,000 question; error messages; licences; Windows 95 / NT 3.51; Simtel path; status-line meanings of Auto / Force Redraw.

## Not tried
REJECT; Auto Redraw off; OK in Contour Setting; several break lines in one file; Random 20,000 and up; whether a real printer prints; running `wine TMAP.EXE` without a virtual desktop; real Windows.

## Seen once, worth a retry
- After reopening, contours at interval 10 are all red (files at 10 did so; one at 2 kept red and blue). That the program "decides again" is an inference.
- File > Close once took away the second toolbar row and left the window; later tries closed the window and kept the toolbars. Not in the guide.
- Shaded relief and 3D with shading look broken (large dark patches, edge-on at some angles). May be wine.
- Loading XYZ into a window that already had a TIN replaced it without asking (the program holds a "replace the existing TIN?" text that did not appear). Not in the guide.
