# Running Knitwear Designer in the box

b-em built as in `programs/nova-cad-bbc/new/notes/how-to.md` (the sideways ROM in start.sh is not needed by this program; any name of an
existing ROM will do). Disc: unzip the original to `$W/unpack/knit.ssd`. Scripts in `tools/`: set `W`, `N` in env.sh.
- `make.sh TAG STYLE UNIT STS ROWS CHEST RIB ARM NECK NECKKEYS WRIST [y]`: a whole garment on a fresh disc copy; the file lands in `made/TAG.pattern`.
  About 4 minutes; run it in the background with `tools/box timeout 500 ...`.
- `freehand.sh TAG`: one Freehand garment.
- At b-em speed 9 (`-sp9`) typed keys repeat and go wrong: use normal speed. Hold SHIFT through the paged instructions.
