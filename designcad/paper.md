# DesignCAD 12: paper space in `.dcd` (from `testdata/paper/`)

OLE2 streams under `PAPER SPACE/`: `Layout Table` (names, tag 5022), `VIEWDATA`, `Print Info`, and per layout `Layout Configuration` and `Contents`. `Contents` holds the windows and the paper's own objects as ordinary tagged objects (`tools/dcdump.py` reads the tags). Lengths are 8 units per mm, origin bottom left of the sheet.

## A window (object with tag 6023 = 91)

Offsets are those of the **value** in `PAPER SPACE/Layout1/Contents`, for the first window in a file with Specific Scale (second window in `ps-two-frames` in brackets). The 1093 offset is 391 in `ps-fit`, which has no 4049; all later ones there are 3 less.

| Tag | Offset | Meaning | Values seen |
|---|---|---|---|
| 3600 | 140, 6 points of 4 doubles | points 1-5: outline, closed. **Point 6 (x at 300, y at 308; second window 720): where the middle of the drawing's extents lands on the paper** | window middle (1188,840) until panned; (1588,1080) after +50,+30 mm; (1388,960) after halving the window: half the old shift |
| 4049 | 391 (811) | byte, there only with Specific Scale | absent: Relative to View Frame; 1 |
| 1093 | 394 (814) | double, **scale = 1 / typed "One Millimeter = N Drawing Units"** | 1 (relative, 100 %), 0.5, 0.1 |
| 6034 | 384 (804) | byte | 0 Perspective; 1 Front and Isometric |
| 4058 | 388 (808) | byte, **view**: its place in the View Setting list (Perspective 0, Front 1, Side, Top, Isometric 4, Parallel, Custom) | 0, 1, 4 seen |
| 1056 | 466 (886) | double, vertical angle, radians | 0; 0.6154816 = 35.2645 deg (isometric) |
| 1057 | 476 (896) | double, **minus** the horizontal angle, radians | 0; -0.7853982 (isometric, box says 45) |
| 4040 | 499 (919) | byte | 1 while centred, 0 after Pan (meaning inferred) |
| 4039 | 496 (916) | byte | 1 in `ps-fit`, 0 in the others; not solved |
| 4042 | 505 (925) | byte, **window outline shown** | 1; 0 with Hide View Frame Outline |

The whole stream's 2200 / 2201 are the extents of everything on the paper.

## The paper's own objects

Same records as in the model, in the same stream after the windows. Line: 6023 = 1, 3600 = (240,1360) (880,1480) for (30,170)-(110,185) mm. Text: 6023 = 13, 5001 = `PAPER SHEET 7`, byte 0x14, `4000001034Arial`; 3600 = (1120,1360) (1575.58,1360) (1120,1400) (1575.58,1400): start (140,170), height 5 mm.

## Also changes, not about the windows

`Summary` tag 8005 counted up 1 to 5 over the first five saves of a sitting (0 in `ps-scale-10-front`, saved after reopening). `Print Info` 1048/1049 and 1050/1051 move between saves, and `Layer` 6026 read 14 in one file and 15 in others: not solved. The icons and `SYMBOLBMP` change with the drawing.

A layout made while the model was in 2D mode once stored 15 and -20 degrees (1056 0.2618, 1057 -0.3491) with 4058 = 0 in the large window, i.e. a perspective view that isn't flat (seen in one discarded file).

## Seeing paper space under Wine

- Paper space draws a black sheet. **Print Preview does show the page and the windows.** It needs a printer: import `setup/scripts/laser.reg`, copy `laser.ppd` to `system32/spool/drivers/w32x86/3/` (here with its Default... lines set to A4), let Wine see `setup/scripts/printcap` as `/run/cups/printcap`, and hide `libcups.so.2` with `/dev/null`.
- In the print box, Setup... closed the program.
- Typed points (`:`) work on the paper, in millimetres.
- Set View named the large window `Front View` once, right after the layout was made; after reopening the file it says `Perspective View`, which is what 4058 = 0 fits.
