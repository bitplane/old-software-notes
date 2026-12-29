# CAD project 1.3 demo: what stands behind the guide

## Done in the running program (Hatari 2.6.1, EmuTOS 1.3, mono ST 4 MB, FONTFIX, REPLAY.ACC moved away)
- The guide's first drawing, in a freshly started program: draw, `REDRAW`, `SAVE`, `Quit` `Ja`, restart, reopen. The first pass
  showed that shapes vanish after text mode and that the sheet preset is `Hoch`; both are now in the guide.
- Drawing tools: see `explored.md` and `../testdata/README.md`.
- Also: group/ungroup (INFO counts), delete/undelete, zoom by icon and by frame, stored view, overview/normal view, pointer move,
  rotation 45°, copy (by count), perpendicular through a fixed point, tangents, `screen FILE` with reopening, placing a library part,
  four areas (second drawing area opened and drawn into), text size, text placement, sheet mismatch message, print refusal,
  TASCHE and NUT crashes, the windows `FASE-RUNDUNG`, `LOT AUF STRECKE`, `TASCHE NUT`, `AUSGABEPARAMETER-NACHKOMMA-MASSE`.

## Only from the help file or README
Everything marked *(help)* or *(readme)*: among others markers' behaviour, freehand smoothing, corner rounding itself, element zoom,
front/back, bisector, curves, append arc, divide, shorten, lengthen, fill area, find, format/rotate text, styles, fonts, grid,
snaps, zero point, pans, pixel scroll, transparent, colour, arrow heads, line editor, `CLIC`, parameters, print window, print job,
library folders, the 1,500 limit, the self-running demonstration.

## Not tried
`calc` `CALC` button, `TRANSFORMIEREN` again (once: the shape left the view), inner tangents, the `M` and `Inch` units, scales,
A0-A3, saving from the lower-right area, moving the library window, any real Atari TOS (no ROM here).

## Seen only once (a reviewer should retry)
- Freeze after `KOPIEREN` straight after a pointer-mode move.
- `ALLES SELEKTIEREN` + `Fett` not changing a text; pointer or text-mode selection was not tried.
- `TRANSFORMIEREN` losing the shape; arc through 3 points giving a full circle (ARC3).
- `JA` in the error box ending with `Fehler # 000` and no save (after the library window).
- `Fehler: 16` at the TASCHE window (twice over two sessions, once possibly caused by the preceding delete).
- Which line icon is dashed and which dotted rests on the saved drawings LINEDASH and LINEDOT.

## Worth a retry
Dimension numbers (no click sequence produced one), closing the library window without the error, `ELEMENTZOOM` with a selection.
