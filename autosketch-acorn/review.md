# Review notes: guide.md for AutoSketch 2.0 (Acorn)

Run in RPCEmu 0.9.5, RISC OS 4.02. Fourth session on a quiet machine: single clicks and typed text arrive reliably; the earlier "lost keys" were the machine's load.

## Verified in the fourth session
- Worked example word for word, name `PLATE`, Quit, emulator restart, Open: all objects, grid and coords back. Nothing needed correcting but small additions.
- Typed points: `x,y`, `r(dx,dy)`, `p(d,a)`, `p(d<a)`; refused `(x,y)`, `d<a`, `r(2<30)`; relative as first point; not snapped; Ortho applies (all checked in saved files).
- Ortho, Frame, Attach (end, mid, centre); Zoom X 2; Last view; Area; Point.
- Settings applied with an effect seen: Attach, Box Array (3x4), Curve, Grid (2,1), Limits, Part base (by pointing, then inserted), Pick (10), Property (color unticked), Ring Array (6), Text (all four values and `romans`), Units (decimal+suffix, architectural).
- Read DXF (own export, adds to the drawing), View slide, Pen info, Plot area and Plot name (dialogs), Ureset (dialog, cancelled), Game (board), keys F3, F10, and F1 (Undo).
- 16 new drawings reopened after a restart (`testdata/png`).

## Open
- A1-A10: Alt_L+F1 did nothing and Alt_R+F1 acted as plain F1 (Undo) in RPCEmu. Shift and Ctrl not tried. Other F keys not pressed.
- Seen once in earlier (loaded) sessions, not retried: Mirror keeps the original; Scale reading 2.2 at 2 units; Angle's picking order; hidden current layer; 16-letter name missing from the list; Group window leaving a line out.
- Not opened or not finished: Plot after changing pens; clip box; Box Array `Fit` and baseline angle; Ring Array pivot method; Part base typed as X,Y; Game not played; `Save`; keyboard pointing; `/R /C /?`; ASUNDO, ASVECT; SETUP0/4, ASINSTALL, ASFORMAT.
- Other displays and plotters; RISC OS 5.
- `typed_snap` has a DXF and a picture; `plate` has no DXF.
