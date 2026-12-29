# ZPCAD: what stands behind the guide

## Tried in the program
Three passes (see explored.md). Creation by typing and all eight mouse tools; selection by square and window, line filter; group and ungroup; detail make / open / transfer / close; delete, undelete, NORTHSEA; zoom, SHOWALL; all POINT, LINE, ELLARC and TRIM construction functions; DIVIDE; vector copy, inverse copy, move, COPY_ROTATE, COPY_REFLECT; MASS functions; KL_WRITE/KL_READ; save, save as, overwrite dialog, load, restart; plot window, HPGL, TEX and C_SOURCE files; C-- editor open, help, leave; EXIT with unsaved changes.
The guide's first drawing was followed step by step in a freshly started program, saved, left, restarted and reopened (PLATE.ZNG had the four lines, circle and text).

## Only from the manual or the program's own texts
Plot placement, rotation, autoscale and detail keys; plotter format forms; serial/parallel output; HINZULADEN, AUSSCHNITT, RS232C, KONFIGURATION; TRMOTHER, TRPLANE, IMOVE, fix-point transforms; selection switches other than lines; most BASIC, TEXT, SHADE, CHARSET commands (names and arguments from the sets' help and source); editor keys other than Alternate+H and Control+X; RASTER, SETAREA; double-click help (our driving was too slow to make a double click).

## Not tried
Sub-menu keys for hatch spacing/angle fields, command-set choice by click, font and placeholder keys, attribute GET/SET/SEL/DRAW keys (the menus were opened; layer, pen, line type and S1 keys were clicked). UNDO/history keys. Running on TOS or real hardware.

## Seen only once: worth a retry
- Bus error while writing HPGL of the TRIM drawing (junk attributes suspected, not proven).
- Junk attributes on trim radius lines (four lines, one session).
- Radius-instead-of-angle in BMASS was seen twice.
- Which key of each layer pair is "current" and which "visible": taken from the built-in help, clicks agreed.
- The u16 before the layer mask as current layer.
- One C_SOURCE file of the same drawing came out 14876 bytes early on and 82937 bytes later; the kept one is the later, complete one. Not explained.
