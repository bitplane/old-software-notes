# Object file (SEQ), written by lines 6180-6290, read by 6100-6170

PRINT# text, one number per CR: `N`, then N x (x,y,z), `M`, then M edge entries (point number, 0 = pen up).
Numbers: leading space or `-`, digits, trailing space, CR; `.5`, `-.25`, `1E-03`, `1E+10`.
BASIC loops run at least once: with M = 0 one stray entry (the 999 left in E(1)) follows. With N = 0 one stray
point would follow (listing; not tried). No header, no view data, no end mark.
Also inside the program itself: `DATA` lines 8020.. (x,y,z ..., 999) and 9020.. (edges ..., 999).

Reader: `tools/read_cadc4.py` (SEQ or D64). Checked: all ten files in `testdata/` give back the typed values.
